# STR_26_29
This github presents the work of Group 29 in course 41934 Advanced Building Information Modeling. It consists of three assignments that together form one project: a tool that supports structural engineers in naming structural elements and their acompanying calculation files during vertical load distribution of a building. Names are generated automatically from each element's position on the grid, its type, and its material.

## [A1: Forensic BIM](./A1)
In the first assignment, we became familiar with the core concepts of OpenBIM. The assignment describes our focus area, the issue we identified, and a possible solution.

## [A2: Use Case](./A2)
In the second assignment, we identified a use case that we are passionate about and want to develop a tool for in A3. It specifies the building we chose to work with and describes the tool we intend to build to solve the identified issue.

## [A3: Teach](./A3)
In the third assignment, we had to teach a subject that we found interesting regarding BIM. What we wanted, was to explain, simply, how geometry is represented in 3D-models. We made a one-pager, that explained the subject and attached it with a 3d-model that you can play with.

## [A4: Tool](./A4)
In the fourth assignment, we built the tool that we planned in A2. The tool automatically generates names for structural elements from an IFC model, using a gridline-based naming convention, which makes it easier to find structual elements and their acompanying calculations. It is written in Python, and it is applied to the IFC model of building #2602. The tool reads an IFC model of building 2602 and extracts the coordinates and orientation of beams, columns and gridlines, with the aim of naming each element by its position on the grid. The tool is not yet finished, so the assignment ends with a list of ideas for students who want to continue the work.

