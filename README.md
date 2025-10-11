# **Assignment 4: "Modification of the ComplexNumber type, addition, multiplication, and 2x2 matrix multiplication using overriden 
# operators & polar coordinates getter"**

**Author:** Faheem Saeed  
**Student Number:** 18133158  
**Course:** MECH 524  

## **README Purpose**
The purpose of this readme is to indicate the required dependencies, how to copy the codebase, install all dependencies, 
and compile it, to allow future developers to contribute.

## **Referenced Material**
Refer to referenced material section in header for main.py to see reference of how AI was utilized in this assignment.

## **Codebase Purpose**
The purpose of this codebase is to calculate the multiplication of 2x2 matrices with objects of a new type called ComplexNumber. 
To do this, a new class called ComplexNumber was created in the codebase. This was implemented in the previous assignment. To simplify
the arithmetic operations in the matrix multiplication method, overloading of operators was used for +, -, and * to change their functionality for ComplexNumber
type objects. Furthermore, a polar_read was added which allows obtaining the polar coordinates of a ComplexNumber object instance with attributes
for the imaginary and real values. The str() method has been overloaded to output an "a ± bi" formatted string when it is called as a method of
an instance which stores the real and imaginary attributes.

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

The math library is included in Python, and so it is not considered as external dependencies.

## **Installation**
1. Install Python 3.1+, pyinstaller releases support Python 3.7 - 3.12

2. Install an IDE like VSCode

3. Clone the repository via bash
    git clone https://github.com/fahs3/M524-HW4.git 
    cd M524-HW4  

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
4. Move the launcher (RUN ME TO RUN APP).bat to the same folder as the .exe outputted in the `dist/` folder titled main.exe
5. Double click the `launcher (RUN APP).bat` file in the dist folder to run the application.
6. The `launcher (RUN APP).bat` runs the main.exe in a new console window and keeps it open after the output is given.