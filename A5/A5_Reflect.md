# A5: Reflect – Group 29

> Course 41934 Advanced Building Information Modeling, 2026
> Focus area: [focus area name]

## Introduction

This is the reflection of the individual group members of group 29. The reflection is based on the course and the associated assignments. 

### Group members

| Member | Studentnumber | Section |
| --- | --- | --- |
| Rasmus | s223669 | [Reflection 1](#reflection-1-name-1) |
| Yusuf | s230596 | [Reflection 2](#reflection-2-name-2) |
| [Name 3] | [Studentnumber] | [Reflection 3](#reflection-3-name-3) |


# Individual reflections

## Reflection 1: [Name 1]

### 1. Your learning experience for the concept you focused on

**Level at the beginning and end of the course**

| Concept| Level at start | Level at end |
| --- | --- | --- |
| IFC-models and geometry extraction | 1 | 4 |

At the start of the course, I had a basic idea of how geometry and objects are stored in an IFC model. Now I understand how to extract that data and use it to build something cool, such as our tool.

**What do you still need to learn?**

- How to use the data (coordinate points) to further develop the tool.
- Which probably comes to being better at coding.

**How might you use OpenBIM in the future?**

Even though I probably won't be working much with OpenBIM myself, I now understand the work of those who do, and I can contribute informed suggestions on how BIM is used in projects.

### 2. Your process of developing the tutorial

**Did the course help you answer or define questions you might need later for your thesis?**

Maybe. If anything, the course sparked an interest in automating tasks that take a long time to do by hand, and that is likely to be the direction of my thesis.

**Would you have preferred less choice in the use cases?**

No, I thought it was great that we were given so much freedom in choosing what to build a tool for. It made us look beyond the problems that typically come up in the OpenBIM world and think about the problems we actually encounter in our own work. Even though our tool may not be a typical OpenBIM tool, it still follows the same idea.

**Was the number of tools OK? Should there be more or fewer, and which would you leave out?**

We did our own tool.

### 3. Your future for Advanced use of OpenBIM

**Are you likely to use OpenBIM tools in your thesis?**

Maybe.

**Are you likely to use OpenBIM tools in your professional life in the next 10 years?**

For sure. I now have an understanding on what I can use it for.

### 4. Wrap-up

Going through A1-A5 took me from a basic idea of how IFC stores geometry and objects to building a tool that uses that data to automatically name structural elements. A1 gave me a better understanding of what OpenBIM is and in how many ways it contributes to a better project. A2 made me reflect on what problems I come across at school and at work, which maybe could be solved with OpenBIM or just coding in general. A3 made me step out of my comfort zone and teach someone else something that I found interesting. I would maybe have wanted that our work on A4 was a bit longer, as we struggled a bit with organising our files in the way it should be, which took away our time on the actual tool. Although I probably won't work much with OpenBIM myself, the course sparked an interest in automating time-consuming tasks, which will likely shape my thesis.


## Reflection 2: Yusuf

### 1. Your learning experience for the concept you focused on
Working with this concept has taught me a lot about how Python "sees" an IFC model. In programs such as Revit, an element like a beam or a column appears as a finished object, but Python only has access to the information stored behind it: the IFC class, the position and the geometry, which is stored as vertices, edges and faces. I learned that extracting useful information from an IFC model is more complex than I first expected. For example, the center coordinates of a beam are not enough to determine its orientation, so the vertices had to be used instead, and singular value decomposition (SVD) was needed to find the longitudinal direction and the start and end points of the beam.

It was important to understand how Python sees an IFC model before building the tool, since the tool can only name an element correctly if the right information is extracted from the model first. This also made me realize that automating a task that is simple for a human, such as reading a drawing and recognizing where a beam is placed, requires the computer to be given the information in a very precise and structured way.

**Level at the beginning and end of the course**

| | Level at start | Level at end |
| --- | --- | --- |
| [Generally] | [1 / 5] | [3 / 5] |

[Short explanation of why you placed yourself at these levels.]
At the start of the course, I thought it was about learning to use a BIM program like Revit. It turned out to be about understanding the backend of BIM programs, meaning how the information in a model is stored and how it can be accessed with code. I did not know much about this beforehand, so I placed myself at a low level at the start, but it was fun to learn something new.

The weekly classes and the work on our tool gave me a much better understanding than I had before, which is why I placed myself at a higher level now. For example, I have learned how Python reads an IFC model and how geometry is stored as vertices, edges and faces. However, I still think there is much more to learn, and I have therefore not placed myself at the highest level.

**What do you still need to learn?**

- [python coding and how python sees a IFC model]
- [More about the concepts of BIM]

**How might you use OpenBIM in the future?**

Since I have chosen a career path as a structural engineer, I do not expect to use OpenBIM very often in my daily work, where the most common tools are the programs used for design and calculations. However, I can see that OpenBIM can be useful in some situations. One example is a tool like the one we tried to make in this course, where information is extracted from an IFC model and used to automate a task, such as naming structural elements before the vertical load distribution is calculated.

Even if I do not work with OpenBIM directly, the course has given me an understanding of how information is stored in a BIM model. This can help me when I collaborate with other disciplines and exchange models, and it makes it easier for me to recognize where tasks can be automated with code.

### 2. Your process of developing the tutorial

**Did the course help you answer or define questions you might need later for your thesis?**

I will not make a thesis related to BIM.

**Would you have preferred less choice in the use cases?**

No, it was okay.

**Was the number of tools OK? Should there be more or fewer, and which would you leave out?**

The number of tools was perfect.

### 3. Your future for Advanced use of OpenBIM

**Are you likely to use OpenBIM tools in your thesis?**

I will not make a thesis related to BIM.

**Are you likely to use OpenBIM tools in your professional life in the next 10 years?**

Maybe. I cant say anything for sure, but i think i will somehow use the things i learned from this course in my professional life. 

### 4. Wrap-up

## Conclusion

This project showed me that something that looks simple, like naming a beam according to where it is placed, is far from simple for a computer. A human can read a drawing and see at once where a beam is, but Python only sees vertices, and the information needed to name an element has to be built step by step, from its geometry to its orientation and, later, its position in the grid.

The course also changed my view of BIM. I started out thinking it was about learning a program, and I ended up understanding that the real value lies in how the information is stored and can be used. Even if I do not work with OpenBIM every day as a structural engineer, I now see more clearly where code can save time and reduce errors.


## Reflection 3: [Name 3]

### 1. Your learning experience for the concept you focused on

**Level at the beginning and end of the course**

| | Level at start | Level at end |
| --- | --- | --- |
| [Concept] | [e.g. 1 / 5] | [e.g. 4 / 5] |

[Short explanation of why you placed yourself at these levels.]

**What do you still need to learn?**

- [point]
- [point]

**How might you use OpenBIM in the future?**

[text]

### 2. Your process of developing the tutorial

**Did the course help you answer or define questions you might need later for your thesis?**

[text]

**Would you have preferred less choice in the use cases?**

[text]

**Was the number of tools OK? Should there be more or fewer, and which would you leave out?**

[text]

### 3. Your future for Advanced use of OpenBIM

**Are you likely to use OpenBIM tools in your thesis?**

[text]

**Are you likely to use OpenBIM tools in your professional life in the next 10 years?**

[text]

### 4. Wrap-up

[Conclude your journey through A1–A5.]

---

# Group summary of the feedback received

**Did the tool address the use case you identified?**

[text, summarising the peer feedback]

**At which stage does the tool work in Advanced Building Design?**

| Stage | Applicable? | Comment |
| --- | --- | --- |
| A | [yes / no] | [comment] |
| B | [yes / no] | [comment] |
| C | [yes / no] | [comment] |
| D | [yes / no] | [comment] |

**Main points from the feedback**

- [point]
- [point]
- [point]

**What we would change based on the feedback**

- [point]
- [point]
