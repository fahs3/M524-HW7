# **Assignment 5: Making UI for ComplexNumber class and allowing user to enter inputs, handling exceptions, demonstrating garbage collection.**

**Author:** Faheem Saeed  
**Student Number:** 18133158  
**Course:** MECH 524  

## **README Purpose**
The purpose of this readme is to indicate the required dependencies, how to copy the codebase, install all dependencies, 
and compile it, to allow future developers to contribute.

## **Referenced Material**
Refer to referenced material section in header for backend.py and frontend.py to see reference of how AI was utilized in this assignment.

## **Codebase Purpose**
The purpose of this codebase was to build on the prior ComplexNumber class produced in the backend.py in Assignment 4. The codebase has a frontend.py which
calls on the backend.py. frontend.py contains code to produce a terminal UI allowing the user to: exit the program, reset the program, and choose if a vector
multiplication or matrix multiplication is desired. Based on the choice chosen, input matrices/vectors will be asked from the user along with the matrix/vector
size. Then, the output will be printed on the screen, and a sister UI will run. This UI will ask if the user wants to output the polar form of the output mutliple.
If the user enters <Y>, the program will print this by first converting the ComplexNumber method attributes to polar form using the polar_read property method in the 
ComplexNumber class for each element in the output and then printing it.

The dunder method __get_attribute__() in python has been overridden to now safely run every method called in a try/ except block. Thus, if any method fails, the
__get_attribute__() method will print the error and the method that failed. If the _debug attribute is set to True, there is an if block which will print the 
successful running of the method.

The __del__() dunder method has been overridden so that if the garbage collector runs and if the _debug attribute is set to True, it will print which object id was deleted.
This is overridden in the ComplexNumber and program_UI classes to print that the UI object/ ComplexNumber object is being deleted, to give visibility to what kind of
object was deleted. The _debug attribute will only be true if a debugger is attached to the code during runtime.

Iterables (if, else and match case) have been used for defensive programming to handle various types of errors in user input. Furthermore, wrappers are used to convert
inputs to desired value formats for proper program functionality. Recursion is used in methods to ask the user to input values again if they input incorrect values.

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

The math, functools, sys, ast, gc libraries are included in Python, and so they are not considered as external dependencies.

## **Installation**
1. Install Python 3.1+, pyinstaller releases support Python 3.7 - 3.12

2. Install an IDE like VSCode

3. Clone the repository via bash
    git clone https://github.com/fahs3/M524-HW5.git 
    cd M524-HW5  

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
2. Run pyinstaller `pyinstaller --onefile frontend.py`
    This creates a distributable folder `dist/` where the final executable is stored, a `.spec` file containing configuration for future builds, and a `build/` folder for temporary files.
3. If you want to add an icon, use the following method:
`pyinstaller --onefile --icon=app.ico frontend.py`
4. Go to the `dist/` folder and double click to run main.exe