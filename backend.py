# ************************************************************ HEADER ************************************************************ #
# - Assignment 6: Exploring Usefulness and Application of Different Collection Types in Python

# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: main.py

# - Purpose: The main code for the program, which implements a class, instantiates objects of it, and stores in various collection types.

# - Description:

# ************************************************************ REFERENCED MATERIAL *********************************************** #

# ChatGPT used for:
# A.)

# ************************************************************ DEPENDENCIES ****************************************************** #
from collections import deque as dq
from faker import Faker
import sys
import functools

# pyinstaller==6.0+ (below dependencies for pyinstaller)
    # altgraph==0.17.4
    # packaging==25.0
    # pefile==2023.2.7
    # pyinstaller==6.16.0
    # pyinstaller-hooks-contrib==2025.9
    # pywin32-ctypes==0.2.3
    # setuptools==80.9.0

# ************************************************************ GLOBAL VARIABLES ************************************************** #

# No global variables present.

# ************************************************************ MAIN CLASS & METHOD DEFINITIONS ************************************** #

    # Class: globaltry_wrapper
    # Arguments: none
    # Logic: A base class used to derive the other classes in backend and frontend from. Contains __getattribute__ method
    # which is used to wrap every method run in a try except block to print errors if present. If no errors, prints that the method was
    # run successfully.

class globaltry_wrapper:

    # Method: __init__(self)
    # Arguments: none
    # Returns: nothing
    # Logic: initializes the object, not used for initializing any variables since wrapper class only for implementing derived classes which use global try wrapper

    def __init__(self) -> None:
        self._debug = True

    # Method: __getattribute__(self, name)
    # Arguments: none
    # Returns: attribute
    # Logic: overrides the default __getattribute__ method to wrap every method call in a try except block.
    # Python runs __getattribute__ everytime an object.method is called, which allows the __getattribute__
    # to intercept all attribute access of an object. Checks if the method can be executed (callable) and is not a dunder method. This
    # avoids running this on non callable attributes like variables stored in the object and on internal python methods like __del__ and __init__.
    # @functools.wraps is used to store the original methods information like its name, etc.
    # If the method runs successfully, and debugging is active, it prints that the method ran successfully. If there is an exception,
    # it prints the error message.

    def __getattribute__(self, name):
        attribute = object.__getattribute__(self, name)
        if callable(attribute) and not name.startswith("__"):
            @functools.wraps(attribute)
            def safe_methodcall(*args, **kwargs):
                try:
                    result = attribute(*args, **kwargs)
                    if self._debug is True:
                        print(f"{name} ran successfully.")
                    return result
                except Exception as e:
                    print(f"{name} has errors: {str(e)}")
            return safe_methodcall
        return attribute

    # Class:
    # Arguments:
    # Logic:

class printer_cmds():

    # Method: __init__(self)
    # Arguments: none
    # Returns: nothing
    # Logic: uses if statement to check if sys.gettrace() indicates that debugging is present
    # If it is, prints the debugging active statement and sets the attribute _debug to True.

    def __init__(self) -> None:
        pass
    
    # Method:
    # Arguments:
    # Returns:
    # Logic:
         
    def generate_text(self) -> None:
        self.print_text = Faker.text(200)
         
    
        
# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.

def main():
    pass

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    #Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
            input("\nPress Enter to exit...")
    except EOFError:
        pass