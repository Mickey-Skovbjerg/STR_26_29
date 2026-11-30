import ifcopenshell.geom
import ifcopenshell.util.shape
import numpy as np


def analyse(model, ifc_type):
    centers, starts, ends = get_line_geometry(model, ifc_type)
    return {
        "element_centers": centers.tolist(),
        "element_starts": starts.tolist(),
        "element_ends": ends.tolist(),
    }


def get_line_geometry(model, ifc_type):
    """Input:\n
    model: The ifc model\n
    ifc_type: The type of ifc element you want to extract line geometry from (column or beam)\n
    Output:\n
    element_centers: (x, y, z)-coordinates for element centers\n
    element_starts: (x, y, z)-coordinates at the start of the element\n
    element_ends: (x, y, z)-coordinates at the end of the element\n
    """
    # Load IFC settings and extract elements
    settings = ifcopenshell.geom.settings()
    elements = model.by_type(ifc_type)
    # Initialize arrays
    element_centers, element_starts, element_ends = [], [], []

    for element in elements:
        try:
            shape = ifcopenshell.geom.create_shape(settings, element)
            # Global vertex coordinates
            vertices = np.array(ifcopenshell.util.shape.get_shape_vertices(shape, shape.geometry))
            # Find main beam direction using PCA
            center = vertices.mean(axis=0)
            U, S, v = np.linalg.svd(vertices - center)
            direction = v[0]
            projections = (vertices - center) @ direction
            # Find endpoints
            start = center + projections.min() * direction
            end = center + projections.max() * direction
            # Store points
            element_centers.append(center)
            element_starts.append(start)
            element_ends.append(end)
        except Exception as e:
            print(f"Could not process element {element.Name}: {e}")

    # Convert to numpy arrays
    element_centers, element_starts, element_ends = np.array(element_centers), np.array(element_starts), np.array(element_ends)
    return element_centers, element_starts, element_ends