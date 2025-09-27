# ************************************************************ HEADER ************************************************************ #
# - Assignment 2: Area of Rectangle Calculator
#
# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: main.py

# - Purpose:

# - Description: Main program source code, which uses a class called ComplexNumber.

# ************************************************************ REFERENCED MATERIAL *********************************************** #

#ChatGPT used for reference on how to use typing notations to indicated expected variable type for classes in Python.
#ChatGPT used for code review - to see if following PEP 8 coding stylization for Python, and determine differences to judge if acceptable or not.
#Style followed is not exactly PEP-8, as Professor Christoph allows following own convention as long as consistency is shown.
#Referenced provided header example to setup header.

# ************************************************************ DEPENDENCIES ****************************************************** #
import sys
import math
import numpy as np
from numpy.typing import NDArray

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

# Class: ComplexNumber
# Arguments: (self)
# Logic: Constructor __init__ runs automatically when you create an object from the class. The methods described below 
# are used to take input from the user, store them in instantiated matrices, and then calculate their multiplication and return a result 
# to the terminal.

class ComplexNumber:

    # Method: __init__
    # Arguments: self
    # Returns: nothing
    # Logic: creates constructor which runs when you make an object from the class
    # It instantiates an object and sets attributes up in the object for both matrices as 2x2 arrays with NaN for values.

    def __init__(self) -> None:
        # self refers to the object being created. __init__ initializes 2 arrays to store the complex numbers and sets all values inside them to NaN.
        # _ before variable name used to indicate that it is a protected attribute in the object and not to use it.
        
        self._matrix_1 = np.full((2,2), np.nan)
        self._matrix_2 = np.full((2,2), np.nan)

    # Method: user_input_nums(self)
    # Arguments: self, matrix (NDArray)
    # Returns: matrix (NDArray complex64): a filled matrix with complex numbers in all the elements of it.
    # Logic: method inside the class which is meant to ask the user for input on the real and imaginary number, and then for each i,j in the inputted matrix
    # fills it with the complex number which is a combination of these numbers.

    def user_input_nums(self, matrix) -> NDArray[np.complex64]:
        for i, j in np.ndindex(matrix):
            real_num = float(input(f"\n 2x2 {matrix}, {i} index, {j} row: Enter the real part of the complex number: "))
            im_num = float(input(f"\n 2x2 {matrix}, {i} index, {j} row: Enter the imaginary part of the complex number (no i, only value): "))
            matrix[i, j] = complex(real_num, im_num)
        return matrix
    
    # Method: two_matrice_fill(self)
    # Arguments: self
    # Returns: nothing
    # Logic: method inside the class which runs the method user_input_nums for each of the two matrices - matrix 1 and matrix 2 in order to reduce code duplication.

    def two_matrice_fill(self):
        self._matrix_1 = self.user_input_nums(self._matrix_1)
        self._matrix_2 = self.user_input_nums(self._matrix_2)

    # Method: area_calculator(self)
    # Arguments: self
    # Returns: area_rect_list (list): a list of 2 floating point numbers which represent the areas of the two rectangles for the parameters provided.
    # Logic: method inside the class which is meant to calculate the area of two rectangles given the parameters for it and store
    # them in a list named area_rect_list.

    def area_calculator(self) -> list[float, float]:

         area_rect_list = [self.width1*self.length1, self.width2*self.length2]
         self.area_rect_list = area_rect_list #storing the list to the object.
         return area_rect_list
    
    # Method: eval_area_similarity(self)
    # Arguments: self
    # Returns: area_similarity_bool (bool): A boolean variables which evaluates to TRUE if both areas are within the relative tolerance, returns FALSE if not.
    # Logic: method inside the class which evaluates the areas in the list of the object area_rect_list. Uses math.isclose to check if
    # both areas are close to each other within the relative tolerance indicated. Returns area_similarity_bool as TRUE/ FALSE.
    # Using the sys library in Python, can get the machine epsilon, the upper bound on approximation error in floating point number systems.
    # Set this value to the relative tolerance - so the values must be within the approximation error range. Relative error used as it determines the tolerance
    # wrt to the area size.
    def eval_area_similarity(self) -> bool:
         area_similarity_bool = math.isclose(self.area_rect_list[0], self.area_rect_list[1], rel_tol=sys.float_info.epsilon)
         return area_similarity_bool
    
# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.

def main():

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    #Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
            input("\nPress Enter to exit...")
    except EOFError:
        pass