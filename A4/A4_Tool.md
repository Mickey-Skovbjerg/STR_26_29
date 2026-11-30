
<p align="center"> <img src="images/cover.png" alt="A4: Tool - 41934 Advanced Building Information Modeling (BIM) - Automatic Naming of Structural Elements from IFC Models Using a Gridline Convention" width="600"> </p>

# Tool description

The tool is used to find the beam and column geometry from an IFC file. The function takes as input, the ifc model `model`, and the `ifc_type`, that can be either `IfcBeam` or `IfcColumn`. The outputs are the `element_centers`, `element_starts` and `element_ends`, which are [x, y, z] coordinates in the global coordinate system. Suggestions on [Future development](#future-development) of the tool is given in the bottom of this file.



# Introduction

Structural engineers need a name for every structural element in a
project in order to carry out calculations, for example of the vertical
load distribution. The name appears both on a plan drawing and a
calculation file, so it connects a result to a specific element. In
practice the elements are often named by hand while reading a plan. A
common approach is to number them in sequence (B101, B102 and so on),
which is quick but says nothing about where an element is. This makes it
harder for other engineers in the project to find the elements and their
results. A gridline-based convention, where the elements are named after
their placement on the gridlines, is clearer, but it takes more time to
apply, and the names must be updated whenever elements are moved.

This tool presents a way to generate names based on gridline-convention
automatically from an IFC model. The tool follows the three BIM purposes
gather, generate and communicate. It is written in Python with
IfcOpenShell, using Blender with the Bonsai plugin, and it is applied to
the IFC model of building #2602. The tool is a prototype: it can extract
the coordinates of beams, columns and gridlines and calculate the
orientation, but the naming itself is not yet implemented. A list with
ideas of future development has been made for students wanting to
continue the work of the tool.

# Naming convention

One of the first things a structural engineer works with is the plan: a
drawing, agreed with the architect, that shows the initial placement of
beams and columns. Before any calculations can be carried out, each
element needs a unique name. The name is what links the plan to the
calculation file, so that every result can be traced back to a specific
element.

<p align="center">
  <img src="images/traditional-naming.png" alt="Figure 1: Sequential numbering of beams and columns." width="600">
</p>

<p align="center"><em>Figure 1: Sequential numbering of beams and columns.</em></p>

There are several ways to name elements. A traditional approach, which
is still common in the industry, is sequential numbering such as B101,
B102 and so on, as shown in Figure 1. It is simple and works
well for small projects. However, the number says nothing about where
the element is. Beams that are next to each other on the plan can end up
with very different numbers, so the reader has to look up each name on
the drawing to find the element.

An alternative is with a gridline convention, shown in Figure 2. Here the name is built from the
element's position on the structural grid: the type of element, the
gridline it runs along, the gridlines it spans between, and the level.

For example, B_A_3-4_01 is a beam along gridline A, between gridlines 3
and 4, on level 01. The location can be read directly from the name,
which makes it faster to find elements on the plan, to organise
calculation files, and to sort and filter them.

<p align="center">
  <img src="images/gridline-based-naming.png" alt="Figure 2: Naming of elements based on gridline-convention." width="600">
</p>

<p align="center"><em>Figure 2: Naming of elements based on gridline-convention.</em></p>

The gridline convention also has drawbacks. Assigning names takes more
time than numbering elements in sequence, and because the names are also
tied to the placement: if an element is moved to another gridline, its
name must change, and the change must be carried over to the calculation
file as well. If this is not done consistently, names and calculations
can end up out of sync, and the documentation becomes difficult to
trust.

These drawbacks can be addressed by generating the names automatically.
A tool that reads the model, determines each element's position relative
to the grid and assigns the name accordingly would remove the time
consuming manual work and risks of human error.

# Concept

The overall concept of the tool is to automatically name structural
elements based on their placement, type and level, so that the names can
be used when calculating the vertical load distribution. In current
practice, the elements are named manually by reading a PDF or a plan
drawing while the calculations are carried out. This is time-consuming
and can lead to human errors and unstructured naming, which becomes
confusing in the long run, especially when dealing with load take-downs.
The tool is therefore intended for structural engineers in the early
design phase, and it can be run again if structural members are added or
left out.

The tool follows the three BIM purposes *gather*, *generate* and
*communicate*. First, the tool gathers information from the IFC model of
building #2602, using Blender with the Bonsai plugin and Python. This
includes the IFC type of each element (beam, column, wall or slab), its
position in the x, y and z directions, its dimensions and its level. The
geometry of each element is stored as vertices, which makes it possible
to calculate the orientation of an element using singular value
decomposition (SVD) and to find the start and end points of straight
beams.

Second, the tool generates a name for each element. The name is based on
the type of the element, the grid lines it is placed on or between, and
its level, following the convention `Type_Gridline_Gridline_Level`. For
example, `B_A_1-2_01` is a beam placed along grid line A between grid
lines 1 and 2 on level 01, while `S_B_1_01` is a column placed at the
intersection of grid lines B and 1 on level 01.

Third, the tool communicates the result through an automatically created
drawing that shows the placement and the name of each element. The
drawing can be compared with the manually drawn model to check that the
tool has identified the right elements and made the right assumptions
about their type. It can also be used to find missing or duplicate
elements, which may indicate that something is wrong with the model.

# Tool

To begin with, the model_name is set to be the path to the IFC model,
the IFC type is chosen (`IfcBeam` or `IfcColumn`). Then the model is
opened using Ifc Open Shell, and the geometry settings are saved to the
variable `settings`.

```python
# Initializing model
model_name = "26_02_D_STR.ifc" # 26-01-D-STR.ifc
ifc_type = "IfcBeam" # IfcColumn
model = ifcopenshell.open(model_name)
settings = ifcopenshell.geom.settings()
```

To represent beams and columns as lines, the `get_line_geometry`
function is used to extract the center point, and the end points of the
beam.

The geometry of the beams and columns are represented with vertices
(points), that connect edges (lines), that forms meshes (planes). The
raw geometry consists of these vertices, which have global coordinates.
The goal is to use those vertices and their global coordinates, to
extract the line geometry of each beam or column in the IFC model.

The function takes the `model` and `ifc_type`. It then finds the elements on that type, and then for each element it finds the shape and extracts the vertices. By a singular value decomposition, the main direction of the beam is found `v[0]`. The centers are saved in `element_centers`, and the start and end points are saved in `element_starts` and `element_ends` respectively as the minimum and maximum projection of the points minus the center. These are then returned from the function.

```python
# Get line geometry function
def get_line_geometry(model, ifc_type):
    # Load IFC and extract elements
    settings = ifcopenshell.geom.settings()
    elements = model.by_type(ifc_type)
    # Initialize arrays
    element_centers, element_starts, element_ends = [], [], []

    for element in elements:
        try:
            shape = ifcopenshell.geom.create_shape(settings, element)
            # Global vertex coordinates
            vertices = np.array(ifcopenshell.util.shape.get_shape_vertices(shape, shape.geometry))
            # Find main beam direction using singular value decomposition (SVD)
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
```

# Future development

The tool is not fully finished, and there is still work that needs to be
done. Therefore we have made a list of things that would need to be
coded, that we didn't have the time or knowledge to do.

**1. Naming based on the coordinates.** At present, the code only
extracts the coordinates of the elements and gridlines and calculates
the orientation of them, but does not use them further. The idea is to
compare the coordinates of the element with the coordinates of the grid,
so that each element is named according to where it is placed.

**2. Using information of IFC-file** The code does not determine whether
an element is a beam or a column, nor which level it is on. This
information is already stored in the IFC file and can be read directly:
the element type is given by the IFC class (for example `IfcBeam` or
`IfcColumn`), and the level by the building storey the element belongs
to (`IfcBuildingStorey`). These things could easily be implemented.

**3. Controlling the results.** We also thought of a way of making sure
the names were correct. The number of generated names should match the
number of elements in the model, and the automatically generated drawing
should be compared with the one drawn manually to find missing or
duplicate elements and incorrectly classified types.

**4. Extension of the naming convention** The naming convention
described above does not support elements that lie between gridlines and
therefore do not start or end on a gridline. An idea to handle this is
to add a sequential number to the name, directly after the gridline the
element starts from. For example in Figure 3, the beam B_B_2+1-3_01 lies along
gridline B, starts after gridline 2 with sequential number 1, and ends
at gridline 3 on level 01. The sequential number makes it possible to
tell apart several elements that start after the same gridline, while
elements that start and end exactly on gridlines keep the original name.

<p align="center">
  <img src="images/elements-between-gridlines.png" alt="Figure 3: Naming of elements between gridlines." width="600">
</p>

<p align="center"><em>Figure 3: Naming of elements between gridlines.</em></p>

# Conclusion

This assignment presented a gridline-based naming convention and a tool that
generates the names automatically from an IFC model. The prototype can
extract the coordinates and geometry of beams, columns and gridlines,
which is the first step, but the naming itself is not yet implemented.
The remaining steps, which could be implemented by future students, are
described in the [Future development](#future-development) section.
