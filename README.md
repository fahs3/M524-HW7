# **Assignment 6: Exploring Usefulness and Application of Different Collection Types in Python**

**Author:** Faheem Saeed  
**Student Number:** 18133158  
**Course:** MECH 524  

## **README Purpose**
The purpose of this readme is to indicate the required dependencies, how to copy the codebase, install all dependencies, 
and compile it, to allow future developers to contribute.

## **Referenced Material**
Refer to referenced material section in header for main.py to see reference of how AI was utilized in this assignment.

## **Codebase Purpose & Collection Types Usage Scenarios**
The purpose of this codebase was to implement the following collections: list, queue, stack, doubly linked list, and dictionary,
and retrieve entries inserted in order to show the usage of different collections. This was done for the scenario of storing and printing
printjob objects, which can be implemented in a real life printer backend. The printer_cmds() class instantiates a printjob object with
attributes for the user, content, print priority, and print status. Various @staticmethod methods in the class autogenerate text and instantiate
the objects, then store them in the collections. Prints are stored in 3 queues according to low, medium, and high priority - queues are useful for
a printer storing printjobs of different priority so that a user can make the printer print in order of priority from high to low. 
Queues are useful as they retreive items using FIFO, which allows processing of objects in the queue according to order they were put in.
Secondly, prints are also stored in a dictionary according to the user key. Thus, a dict can be used in a printer backend to print all jobs for a specific user
in the printer terminal, while other users jobs can be paused. Thirdly, all printjob objects are stored in a doubly linked list. This is useful
in a printer scenario as a user can delete a printjob in any point of the linked list and the nodes pointers can update to dynamically resize the linked list.
This is useful compared to deleting an item from a list as in a linkedlist the remainder of the nodes do not need to be shifted like objects in a list would,
thus for a large amount of prints, a linked list is better as it takes O(1) to delete a printjob in the linked list. A stack is utilized everytime a print
occurs to store the completed print jobs. A stack is useful for a printer backend as it uses LIFO, so allows easy retreival of the most recent print done
O(1). Lastly, a list is useful as it is indexible which allows us to go directly to a certain job - e.g.: middle job for printing and quickly index through
it in a printer to print jobs in order of creation. Moreover, it is mutable, so in a printing scenario, a user can easily replace an incorrectly entered
print job with another one as long as the index of the print job entered is known.

## **Features**
- Inputted statements in main.py printed in terminal when executable is run, and waits for user to press enter to exit.

## **Dependencies & Frameworks**
pyinstaller==6.0+ (below dependencies for pyinstaller)
    [altgraph==0.17.4
    packaging==25.0
    pefile==2023.2.7
    pyinstaller==6.16.0
    pyinstaller-hooks-contrib==2025.8
    pywin32-ctypes==0.2.3
    setuptools==80.9.0]

colorama==0.4.6
Faker==37.12.0

## **Installation**
1. Install Python 3.1+, pyinstaller releases support Python 3.7 - 3.12

2. Install an IDE like VSCode

3. Clone the repository via bash
    git clone https://github.com/fahs3/M524-HW6
    cd M524-HW6  

4. Create and activate virtual environment, installing all dependencies:

`python -m venv M524`
`M524\Scripts\activate`  

5. Install dependencies found in requirements.txt

`pip install -r requirements.txt`  

6. If future dependencies added to the project, use `pip freeze > requirements.txt` to update dependency file.

## **Debugging Instructions**
Using VSCode or similar, after setting up virtual environment and installing dependencies, the developer can
utilize the debugger to step through the code. This can be done by setting breakpoints by clicking the left of the
row number in main.py, and setting red breakpoints where outputs can be analyzed and code can be stepped through
line by line. To run the debugger, use the keybinding `CTRL+F5` or click the downwards chevron next to the run icon and
press `Python Debugger: Debug Python File.`

## **Tested Platform/ Versions**
1. Operating System: Windows 11
2. Hardware: PC
3. Python Version: Python 3.1+. pyinstaller releases support Python 3.7 - 3.12.

## **Compiling & Execution**
1. Navigate to project folder in your terminal (bash)
2. Run pyinstaller `pyinstaller --onefile main.py`
    This creates a distributable folder `dist/` where the final executable is stored, a `.spec` file containing configuration for future builds, and a `build/` folder for temporary files.
3. If you want to add an icon, use the following method:
`pyinstaller --onefile --icon=app.ico main.py`
4. Go to the `dist/` folder and double click to run main.exe