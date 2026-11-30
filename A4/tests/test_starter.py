import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import ifcopenshell
import ifcopenshell.guid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from get_line_geometry.src.main import analyse
from runall import run_analyses, save_result


EMPTY_GEOMETRY = {
    "element_centers": [],
    "element_starts": [],
    "element_ends": [],
}


class StarterTests(unittest.TestCase):
    def test_runner_uses_python_settings_and_allows_argument_override(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            capability = root / "capability"
            capability.mkdir()
            shutil.copy2(ROOT / "runall.py", capability / "runall.py")
            shutil.copytree(ROOT / "get_line_geometry", capability / "get_line_geometry",
                            ignore=shutil.ignore_patterns("__pycache__", "results"))
            source = capability / "building with spaces.ifc"
            model = ifcopenshell.file(schema="IFC4")
            model.create_entity("IfcWindow", GlobalId=ifcopenshell.guid.new())
            model.write(str(source))
            settings = capability / "settings.py"
            settings.write_text(f"MODEL_PATH = {source.name!r}\n", encoding="utf-8")
            command = [sys.executable, "-B", str(capability / "runall.py")]
            process = subprocess.run(command, cwd=root, capture_output=True, text=True)
            self.assertEqual(process.returncode, 0, process.stderr)
            output = next((capability / "beam_line_geometry" / "results").glob("run-*/result.json"))
            self.assertEqual(json.loads(output.read_text()), EMPTY_GEOMETRY)
            settings.write_text("MODEL_PATH = ''\n", encoding="utf-8")
            failed = subprocess.run(command, cwd=root, capture_output=True, text=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("Set MODEL_PATH", failed.stderr)
            override = subprocess.run(command + [str(source)], capture_output=True, text=True)
            self.assertEqual(override.returncode, 0, override.stderr)
            self.assertEqual(len(list((capability / "beam_line_geometry" / "results").iterdir())), 2)

    def test_multiple_analyses_keep_results_separate_and_share_the_loaded_model(self):
        model = ifcopenshell.file(schema="IFC4")
        model.create_entity("IfcWindow", GlobalId=ifcopenshell.guid.new())
        received = []

        def second_analysis(input_model):
            received.append(input_model)
            return {"checked": True}

        with tempfile.TemporaryDirectory() as directory:
            with patch("runall.ANALYSES", {"beam_line_geometry": lambda model: analyse(model, "IfcBeam"), "second": second_analysis}):
                run_analyses(model, directory)
            results = Path(directory)
            first = next((results / "beam_line_geometry").glob("run-*/result.json"))
            second = next((results / "second").glob("run-*/result.json"))
            self.assertEqual(json.loads(first.read_text()), EMPTY_GEOMETRY)
            self.assertEqual(json.loads(second.read_text()), {"checked": True})
            self.assertIs(received[0], model)

    def test_default_results_are_inside_each_analysis_folder(self):
        model = ifcopenshell.file(schema="IFC4")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch("runall.__file__", str(root / "runall.py")):
                run_analyses(model)
            for name in ("beam_line_geometry", "column_line_geometry"):
                output = next((root / name / "results").glob("run-*/result.json"))
                self.assertEqual(json.loads(output.read_text()), EMPTY_GEOMETRY)

    def test_analysis_accepts_a_model_with_no_matching_elements(self):
        model = ifcopenshell.file(schema="IFC4")
        self.assertEqual(analyse(model, "IfcBeam"), EMPTY_GEOMETRY)
        self.assertEqual(analyse(model, "IfcColumn"), EMPTY_GEOMETRY)

    def test_analysis_extracts_geometry_as_json_compatible_coordinates(self):
        model = ifcopenshell.file(schema="IFC4")
        origin = model.createIfcAxis2Placement3D(model.createIfcCartesianPoint((0., 0., 0.)))
        context = model.createIfcGeometricRepresentationContext(
            None, "Model", 3, 1.e-5, origin, None,
        )
        profile = model.createIfcRectangleProfileDef("AREA", None, None, 2., 2.)
        solid = model.createIfcExtrudedAreaSolid(
            profile, origin, model.createIfcDirection((0., 0., 1.)), 10.,
        )
        shape = model.createIfcShapeRepresentation(context, "Body", "SweptSolid", [solid])
        representation = model.createIfcProductDefinitionShape(None, None, [shape])
        model.create_entity(
            "IfcBeam", GlobalId=ifcopenshell.guid.new(), Representation=representation,
        )
        result = json.loads(json.dumps(analyse(model, "IfcBeam"), allow_nan=False))
        self.assertEqual(result["element_centers"], [[0., 0., 5.]])
        endpoints = result["element_starts"] + result["element_ends"]
        self.assertEqual(sorted(endpoints), [[0., 0., 0.], [0., 0., 10.]])
        self.assertEqual(analyse(model, "IfcColumn"), EMPTY_GEOMETRY)

    def test_runner_preserves_input_and_previous_results(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "example.ifc"
            model = ifcopenshell.file(schema="IFC4")
            model.create_entity("IfcWindow", GlobalId=ifcopenshell.guid.new())
            model.write(str(source))
            original = source.read_bytes()
            results = root / "results"
            for _ in range(2):
                process = subprocess.run(
                    [sys.executable, "-B", str(ROOT / "runall.py"),
                     str(source), "--results-dir", str(results)],
                    capture_output=True, text=True,
                )
                self.assertEqual(process.returncode, 0, process.stderr)
                self.assertIn("Result saved to:", process.stdout)
            outputs = list(results.glob("*/run-*/result.json"))
            self.assertEqual(len(outputs), 4)
            for output in outputs:
                self.assertEqual(json.loads(output.read_text()), EMPTY_GEOMETRY)
            self.assertEqual(source.read_bytes(), original)
            source.write_text("not an IFC", encoding="utf-8")
            failed = subprocess.run(
                [sys.executable, "-B", str(ROOT / "runall.py"),
                 str(source), "--results-dir", str(results)],
                capture_output=True, text=True,
            )
            self.assertNotEqual(failed.returncode, 0)
            self.assertEqual(len(list((results / "beam_line_geometry").iterdir())), 2)

    def test_import_has_no_model_loading_or_output_side_effects(self):
        with tempfile.TemporaryDirectory() as directory:
            process = subprocess.run(
                [sys.executable, "-B", "-c",
                 f"import sys; sys.path.insert(0, {str(ROOT)!r}); import get_line_geometry.src.main; "
                 "from unittest.mock import patch; import ifcopenshell; "
                 "guard = patch('ifcopenshell.open', side_effect=AssertionError('model opened on import')); "
                 "guard.start(); import runall; guard.stop()"],
                cwd=directory, capture_output=True, text=True,
            )
            self.assertEqual(process.returncode, 0, process.stderr)
            self.assertEqual(process.stdout, "")
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_invalid_result_is_not_written(self):
        with tempfile.TemporaryDirectory() as directory:
            results = Path(directory) / "results"
            for invalid in [object(), {"count": float("nan")}]:
                with self.assertRaises((TypeError, ValueError)):
                    save_result(invalid, results)
            self.assertFalse(results.exists())


if __name__ == "__main__":
    unittest.main()
