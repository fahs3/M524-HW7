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
from itertools import product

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
    # It sets up NaN 2x2 arrays for the summation matrix and the multiplication matrix.

    def __init__(self) -> None:
        # _ before variable name used to indicate that it is a protected attribute in the object and not to use it.
        # Initializing the matrices holding the values, and the list for the values passed onto it.
        self._matrix_1, self._matrix_2, self._multiply_matrix = ([[float('nan') for _ in range(2)] for _ in range(2)] for _ in range(3))
        self.real_val_list, self.im_val_list = ([float('nan') for _ in range(4)] for _ in range(2))

    # Method: user_input_write(self)
    # Arguments: self, real, im
    # Returns: _complex_num: a complex number with the real and imaginary parts inputted by the user.
    # Logic: method inside the class which uses input values on the real and imaginary number, and determines the
    # complex number which is a combination of these numbers and returns it. The im and real are
    # local variables in the method which are erased once the method is completed - thus preventing access to this value.

    def user_input_write(self, real, im) -> float:

        if math.isnan(real) or math.isnan(im):
            raise ValueError("A NaN value cannot be provided in the input for either im or real numbers.")
            sys.exit(1)
        
        self._real_num = real #setting up attribute in the object for the real number
        self._im_num = im #setting up attribute in the object for the imaginary number
        self._complex_num = real + im*1j #setting the _complex_num to an attribute in the object
        return self._complex_num
    
    # Method: user_input_read(self)
    # Arguments: self
    # Returns: nothing
    # Logic: method inside the class which is meant to read the real and imaginary values present in the class - in this case since
    # real and im are local instances of the user_input_write method, they are deleted once the method is complete. To read
    # the numbers inputted by the user, the self._complex_num attribute in the object can be used.

    def user_input_read(self):
        return self._complex_num.real, self._complex_num.imag
    
    # Method: matrice_fill(self)
    # Arguments: self
    # Returns: nothing
    # Logic: method inside the class which runs the method user_input_nums for each value in a matrix in order to reduce code duplication.

    def matrix_fill(self, matrix, matrix_name: str):
        row_lg, col_lg = len(matrix), len(matrix[0]) # gives number of rows and columns (Iist lengths)

    # Using product from iterrows, computes all possible iterables from the input for i, j indices
        for i, j in product(range(row_lg), range(col_lg)):
            print(f"Entering values for {matrix_name}, row {i}, column {j}:")
            matrix[i, j] = self.user_input_nums()
            print(f"The complex number is: {self._complex_num}\n")

    # Method: populate_both_matrices(self)
    # Arguments: self
    # Returns: nothing
    # Logic: method inside the class which utilizes matrice_fill to fill previously initialized matrix 1 and 2.

    def populate_both_matrices(self):
        self.matrix_fill(self._matrix_1, "matrix_1")
        self.matrix_fill(self._matrix_2, "matrix_2")

    # Method: complex_addition(self, complex_num1, complex_num2)
    # Arguments: self, complex_num1, complex_num2
    # Returns: added_complex_num
    # Logic: method inside the class which utilizes both 2 complex numbers, sums them, and returns summed complex value.

    def complex_addition(self, complex_num1, complex_num2):
        _real_num_list = [complex_num1.real, complex_num2.real]
        _im_num_list = [complex_num1.imag, complex_num2.imag]
        _added_complex_num = sum(_real_num_list) + sum(_im_num_list)*1j
        return _added_complex_num


    # Method: complex_multiplication(self, complex_num1, complex_num2)
    # Arguments: self, complex_num1, complex_num2
    # Returns: multiplied_complex_num
    # Logic: method which multiplies 2 complex numbers together.

    def complex_multiplication(self, complex_num1, complex_num2):
        _real_num_list = [complex_num1.real, complex_num2.real]
        _im_num_list = [complex_num1.imag, complex_num2.imag]
        _multiplied_complex_num = ((_real_num_list[0]*_real_num_list[1] 
                                   - _im_num_list[0]*_im_num_list[1]) 
                                   + (_im_num_list[0]*_real_num_list[1] 
                                      + _real_num_list[0]*_im_num_list[1]))
    
        return _multiplied_complex_num
    
    # Method: complex_matrix_multiplication(self)
    # Arguments: self
    # Returns: multiplied_complex_matrix
    # Logic: method which multiplies 2 complex matrices together.

    def complex_matrix_multiplication(self):
        for i in np.ndindex(self._multiply_matrix.shape):
            for j in np.ndindex(self._multiply_matrix.shape):
                self._multiply_matrix[i,j] = self.complex_addition(self.complex_multiplication(self._matrix_1[i,j], self._matrix_2[i,j]), 
                                                                self.complex_multiplication(self._matrix_1[i,j+1], self._matrix_2[i+1,j]))


# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.

def main():
    #Defining initial values to be passed into the instance of the class (matrices provided)
    real_list_1 = [1, 2, 0, 2]
    im_list_1 = [1, 0, 0, 5]

    real_list_2 = [5, 0, 0, -11.1]
    im_list_2 = [-5, -2, 4.2, 0]

    #Initializing class instance in object
    complex_matrix_obj = ComplexNumber()

    complex_matrix_obj.populate_both_matrices()
    complex_matrix_obj.matrix_addition()
    print(f"The summed matrix is: {complex_matrix_obj._sum_matrix}")

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    #Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
            input("\nPress Enter to exit...")
    except EOFError:
        pass