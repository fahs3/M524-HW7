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
import sys
import os
from colorama import init, Fore, Back, Style
from backend import globaltry_wrapper

# ************************************************************ GLOBAL VARIABLES ************************************************** #

# No global variables present.

# ************************************************************ MAIN CLASS & METHOD DEFINITIONS ************************************** #

    # Class:
    # Arguments:
    # Logic:

class printer_view(globaltry_wrapper):

    # Method: __init__(self)
    # Arguments: none
    # Returns: nothing
    # Logic: sets debug object attribute to false to prevent inherited globaltry_wrapper __getattribute__ dunder method from
    # printing if a method call was run successfully. Stores ASCII logo art for UI, and initializes __col_size attribute
    # (terminal column size) for centering all print statements using the ctrp method. Stores the __welcome_line, __exit_line,
    # and __user_dict for the printer UI as object attributes. Prints the logo and the welcome line using colorama library
    # for color and formatting. Refer to colorama documentation for guide on how to use methods.

    def __init__(self) -> None:
         self._debug = False
         self.__col_size = os.get_terminal_size().columns
         self.__welcome_art = r"""
            O O
           dO Ob
          dOO OOO
         dOOO OOOb
        dOOOO OOOOb
        OOOOO OOOOO
        OOOOO OOOOO
        OOOOO OOOOO
        YOOOO OOOOO
         YOOO OOOP
    oOOOOOOOOOOOOb
  oOOOOOOOOOOOOOOOb
 oOOOO OOOOOOOOOOOO
OOOOOOOOOOOOOOOOOOO
OOOOOOOOOOOOOOOOOOP
OOOOOOOOOOOOOOOOOP
 YOOOOOOOOOOOOOOP
   YOOOOOOOOOOOP
  %%%%%%%%%%%%%%
 %%%%%%%%%%%%%%%%
         """

         self.__welcome_line = "WILD RABBIT PRINTER OS 1.1"
         self.__exit_line = "GOODBYE"

         self.__user_dict = {"A":"Andrea (A)",
                             "J":"Jack (J)",
                             "S":"Stephanie (S)",
                             "C":"Carl (C)"}

         try:
            for line in self.__welcome_art.splitlines():
                self.ctrp(Style.BRIGHT + Fore.MAGENTA + line)
         except:
            pass
        
         self.ctrp(Style.BRIGHT + Fore.MAGENTA + self.__welcome_line)

    # Method: 
    # Arguments:
    # Returns:
    # Logic:
         
    def ctrp(self, cmd) -> None:
        print(cmd.center(self.__col_size))

    # Method:
    # Arguments:
    # Returns:
    # Logic:

    def print_UI(self, dict) -> None:
        for key in dict:
            self.ctrp(Fore.LIGHTGREEN_EX + f"{key}: {dict[key][0]}")

    # Method:
    # Arguments:
    # Returns:
    # Logic:
         
    def main_UI(self) -> None:
        action_dict = {"H": ["Print History",""],
                       "I": ["Print According to Priority",""],
                       "P":["New Print Addition",""]}

        self.ctrp(Fore.YELLOW + Style.BRIGHT + "PRINTS IN QUEUE:")
        self.ctrp(Fore.LIGHTGREEN_EX + "CHOOSE COMMAND")
        self.print_UI(action_dict)

    # Method:
    # Arguments:
    # Returns:
    # Logic:

    def newprint_UI(self) -> None:
        self.ctrp("CHOOSE USER TO PRINT")
        self.print_UI(self.__user_dict)
        self.ctrp("SET PRIORITY:\n" \
        "L: LOW PRIORITY \n" \
        "M: MEDIUM PRIORITY \n" \
        "H: HIGH PRIORITY \n")

    # Method:
    # Arguments:
    # Returns:
    # Logic:

    def main_fetch(self):
        pass

# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.

def main():
    init(autoreset=True)
    view_inst = printer_view()
    view_inst.main_UI()

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    #Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
            input("\nPress Enter to exit...")
    except EOFError:
        pass