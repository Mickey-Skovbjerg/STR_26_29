# STR_26_29
This repository contains the work of Group 29 in course 41934 Advanced Building Information Modeling (2026). It consists of five assignments that together form a single project, including a tool that helps structural engineers name structural elements and their associated calculation files during vertical load distribution. Names are generated automatically from each element's gridline position, type, and material extracted from an IFC-model.

## [A1: Forensic BIM](./A1)
In the first assignment, we became familiar with the core concepts of OpenBIM. The assignment describes our focus area, the issue we identified, and a possible solution.

## [A2: Use Case](./A2)
In the second assignment, we identified a use case that we are passionate about and want to develop a tool for in A4. It specifies the building we chose to work with and describes the tool we intend to build to solve the identified issue.

## [A3: Teach](./A3)
In the third assignment, we had to teach a subject that we found interesting regarding BIM. What we wanted, was to explain, simply, how geometry is represented in 3D-models. We made a one-pager, that explained the subject and attached it with a 3d-model that you can play with.

## [A4: Tool](./A4)
In the fourth assignment, we built the tool that we planned in A2. The tool automatically generates names for structural elements from an IFC model, using a gridline-based naming convention, which makes it easier to find structual elements and their acompanying calculations. It is written in Python, and it is applied to the IFC model of building #2602. The tool reads the IFC model and extracts the coordinates and orientation of beams, columns and gridlines, with the aim of naming each element by its position on the grid. The tool is not yet finished, so the assignment ends with a list of ideas for students who want to continue the work.

## [A5: Reflect](./A5)
In the fith and last assignment, we reflected on what we each have learned in this course.