**About the tool**
When doing structural calculations, the naming of structural elements is often made manually with human mistakes. It can sometimes be unstructured and confusing in the long run, especially when dealing with load take downs. The main idea was to create a tool, that could do the naming of the structural elements automatically based on the geometry and placement of the structural elements in relation to the grid lines.

The get_line_geometry function takes as input an IFC model, and a string that is either "IfcColumn" or "IfcBeam", depending on which IFC geometry you wish to extract. It produces three outputs: element_center, element_start and element_end - in that order. All outputs are in (x, y, z) format.

The function can be found in the jupyter notebook file 'functions.ipynb'. An example of how the function can be used is given in 'beams.ipynb', where the beam coordinates are extracted, and then used to plot all the beams in the building in a 3D interactive plot. Afterwards is an example of how the function takes all the vertices and plots the line geometry for a beam that has a more complex geometry.

**Advanced Building Design**
- What Advanced Building Design Stage (A,B,C or D) would your tool be usefuL?
- Which subjects might use it?
- What information is required in the model for your tool to work?





**Introduction**
