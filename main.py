# ************************************************************ HEADER ************************************************************ #
# - Assignment 4: Modification of the ComplexNumber type, addition, multiplication, and 2x2 matrix multiplication using overriden 
# operators & polar coords. getter

# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: main.py

# - Purpose: Creating a class of the ComplexNumber type, storing methods in it which allow initialization of object,
# getting of the real and imaginary parts, conversion of the complex number to polar coordinates and getting of them. 
# Overloads Python operands +, -, and * for working with ComplexNumber type objects. Overwrites Python str() for converting 
# ComplexNumber type objects to string complex number output. Uses operands to do matrix multiplication of 2 2x2 matrices 
# provided in prior assignment.

# - Description: Main program source code, which uses a class called ComplexNumber. In this class there are different methods to create a new
# type ComplexNumber object, and perform addition, multiplication on 2 objects as well. This code modifies the previous assignment code
# by using the overloading OOP principle to change the functionality of the +, *, and - operands for the ComplexNumber object.
# These operands are used to do matrix multiplication on a 2x2 matrix of ComplexNumber type objects. 
# The main() function inputs 2 prescribed matrices in the previous assignment, and stores them in a 2D list with type ComplexNumber objects. 
# It calls on the matrix multiplication method to give the result of multiplying the matrices with each other, and prints the input matrices
# as well as the result of the calculation. The str() method has been overwritten to output an "a ± bi" formatted string when it is called as a method of
# an instance which stores the real and imaginary attributes.

# ************************************************************ REFERENCED MATERIAL *********************************************** #

# This section keeps the references for Assignment 3, and adds onto them. 
# ChatGPT used for:

# Assignment 3 References:
# A.) Code review and catching any errors.
# B.) To see if following PEP 8 coding stylization for Python, and determine differences to judge if acceptable or not.
# Style followed is not exactly PEP-8, as Professor Christoph allows following own convention as long as consistency is shown.
# C.) To understand libraries - such as math.isnan to check if there is a NaN value in the matrix.
# D.) The general nested for loop structure for matrix multiplication for 2x2 matrices.
# E.) To understand how @property is used in Python to create a read only method.
# F.) To understand utilization of raise ValueError
# G.) To understand how to create an empty matrix of NaN values to initialize the multiply_matrix and literal_matrix.
# H.) To simplify the ComplexNumber matrix to a list of complex values without using for loops
# I.) To understand list comprehension to simplify using the get_litmatrix method for all 3 ComplexNumber type matrices to convert
# them to complex number value 2D lists.
# J.) To obtain the methods that need to be overridden for the base operators in Python *, +, -, str().

# # Assignment 4 References:
# A.) Code review and catching any errors.
# B.) To understand which base methods needed to be overloaded/ overwritten for +, -, *, str()
# C.) To check if it was possible to do inline if else for __str__(self).
# D.) To review the if else arguments required to consider all cases for the __str__(self) overwritten method.
# E.) To check which method called out for rounding sig figs in Python as round(x, sig figs)

# ************************************************************ DEPENDENCIES ****************************************************** #
import math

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

class ComplexNumber:

    # Method: __init__(self, real, im)
    # Arguments: self, real, im
    # Returns: nothing
    # Logic: constructor method inside the class which uses input values on the real and imaginary number, 
    # sets it to attributes in the instance. __ means case mangled in python, will add the class name before the 
    # variable name so cannot call the exact variable name. There is a check for if a NaN value is passed, and if 
    # so it will raise a value eror and exit the program, otherwise the object will be successfully initialized.

    def __init__(self, real, im) -> None:

        if math.isnan(real) or math.isnan(im):
            raise ValueError("A NaN value cannot be provided in the input for either im or real numbers.")

        else:
            self.__real_num = real
            self.__im_num = im

    # Method: read(self)
    # Arguments: self
    # Returns: self.__real_num, self.__im_num
    # Logic: reads the imaginary number and real number attributes inside the object and returns it.
    
    @property
    def read(self):
        return self.__real_num, self.__im_num
    
    # Method: polar_read(self)
    # Arguments: self
    # Returns: (_abs_val, _phase_val) -> tuple
    # Logic: uses the imaginary and real attributes in the object to determine polar coordinates and returns it in a tuple.
    # Used single underscore for variable naming to show future dev. that these are local variables only in the method,
    # and to not expect them to be available outside the method, since they are not stored in the object as attributes.
    # Rounds the polar coordinates to 2 decimal places.

    @property
    def polar_read(self):
        _abs_val = math.sqrt(math.pow(self.__real_num, 2) + math.pow(self.__im_num, 2))
        _phase_val = math.atan2(self.__im_num, self.__real_num)
        return (round(_abs_val, 2), round(_phase_val, 2))
    
    # Methods: __add__(complex_num1, complex_num2)/ __sub__(complex_num1, complex_num2)/ __mul__(complex_num1, complex_num2)
    # Arguments: complex_num1, complex_num2
    # Returns: ComplexNumber(real_sum, im_sum)/ ComplexNumber(real_diff, im_diff)/ ComplexNumber(mul_complexnum_real, mul_complexnum_im)
    # Logic: Uses 2 complex number objects and adds/ substracts/ multiplies them by breaking them down into their 
    # real and imaginary parts using the read method then doing addition, substraction, or multiplication based on 
    # standard procedures for two complex numbers. Returns a new ComplexNumber object with the results of the operation done.

    def __add__(complex_num1, complex_num2):
        real_sum = complex_num1.read[0] + complex_num2.read[0]
        im_sum = complex_num1.read[1] + complex_num2.read[1]
        return ComplexNumber(real_sum, im_sum)
    
    def __sub__(complex_num1, complex_num2):
        real_diff = complex_num1.read[0] - complex_num2.read[0]
        im_diff = complex_num1.read[1] - complex_num2.read[1]
        return ComplexNumber(real_diff, im_diff)
    
    def __mul__(complex_num1, complex_num2):
        real_num_list = [complex_num1.read[0], complex_num2.read[0]]
        im_num_list = [complex_num1.read[1], complex_num2.read[1]]
    
        mul_complexnum_real = (real_num_list[0]*real_num_list[1] 
                                   - im_num_list[0]*im_num_list[1])
        
        mul_complexnum_im = (im_num_list[0]*real_num_list[1]
                                      + real_num_list[0]*im_num_list[1])
            
        return ComplexNumber(mul_complexnum_real, mul_complexnum_im)
    
    # Method: __str__(self)
    # Arguments: self
    # Returns: string with complex number presented in a ± bi.
    # Logic: Gets the read and imaginary attributes of a complex number object and formats them 
    # into a string "a ± bi". Uses if else logic to assign operator based on imaginary number 
    # attribute sign. Returns this string.

    def __str__(self):
        return (
            "0" if self.__real_num == 0 and self.__im_num == 0 else
            f"{self.__real_num}" if self.__im_num == 0 else
            f"{self.__im_num}i" if self.__real_num == 0 else
            f"{self.__real_num} + {self.__im_num}i" if self.__real_num != 0 and self.__im_num >= 0 else
            f"{self.__real_num} - {abs(self.__im_num)}i")

    # Method: complexmatrix_multiplication(matrix1, matrix2)
    # Arguments: matrix1, matrix2
    # Returns: multiply_matrix
    # Logic: Uses the prior overloaded operators + and * (@staticmethod so can be used without an instance) to multiply
    # 2 2x2 matrices with the ComplexNumber type and returns the multiply_matrix with new ComplexNumber objects
    # inside from the matrix multiplication process.

    @staticmethod
    def complexmatrix_multiplication(matrix1, matrix2):
        _matrix_size = len(matrix1)
        multiply_matrix = [[float('nan') for _ in range(_matrix_size)] for _ in range(_matrix_size)]
        
        for i in range(_matrix_size):
            for j in range(_matrix_size):
                multiply_matrix[i][j] = (((matrix1[i][0] * matrix2[0][j])) + 
                                         (matrix1[i][1] * matrix2[1][j]))
        return multiply_matrix
    
    # Method: return_literalmatrix(matrix)
    # Arguments: matrix
    # Returns: litmatrix
    # Logic: Uses the cell in row and row in matrix python functionality to obtain each 
    # ComplexNumber type object in the 2D list, use the str() overwritten method, then 
    # return the matrix with complex number strings instead of objects for printing in the terminal.

    @staticmethod
    def getlitmatrix(matrix): 
        litmatrix = [[str(cell) for cell in row] for row in matrix]
        return litmatrix

# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.

def main():
    # Setting up initial matrices based on the required example in Assignment 3, 
    # then creating ComplexNumber objects with real and imaginary numbers as inputs.

    matrix1 = [[ComplexNumber(1,1), 
                 ComplexNumber(2, 0)],
                 [ComplexNumber(0,0),
                  ComplexNumber(2,5)]]

    matrix2 = [[ComplexNumber(5,-5), 
                 ComplexNumber(0, -2)],
                 [ComplexNumber(0,4.2),
                  ComplexNumber(-11.1,0)]]
    
    multiply_matrix_1 = ComplexNumber.complexmatrix_multiplication(matrix1, matrix2)
    matrix_list_1 = [matrix1, matrix2, multiply_matrix_1]

    input_litmatrix1, input_litmatrix2, output_litmatrix1 = [ComplexNumber.getlitmatrix(matrix) for matrix in matrix_list_1]
    
    print(f"The input matrix 1 provided is: \n {input_litmatrix1[0]}\n{input_litmatrix1[1]}\n")
    print(f"The input matrix 2 provided is: \n {input_litmatrix2[0]}\n{input_litmatrix2[1]}\n")
    print(f"The multiplication matrix for matrix 1 and 2 is: \n {output_litmatrix1[0]}\n{output_litmatrix1[1]}\n")

    complexnum_list = [ComplexNumber(3,5), 
                  ComplexNumber(3,-5),
                  ComplexNumber(0,5),
                  ComplexNumber(0,-5),
                  ComplexNumber(3,0),
                  ComplexNumber(0,0)]

    print("The complex number values in the assignment were outputted as polar coordinates:",
          f"\n{[cell.polar_read for cell in complexnum_list]}\n")
    
    print("The first two complex number values in the assignment list were substracted to prove operand implementation:",
          f"\n{complexnum_list[0]-complexnum_list[1]}\n")
    
    complexnum_instance = ComplexNumber(3,5)
    
    try:
        print("The complex number instance was outputted as follows using the str() base python method:",
              f"\n{object.__str__(complexnum_instance)}\n")
        print("The complex number instance was outputted as a string using the overriden str() method:",
              f"\n{str(complexnum_instance)}")
    except:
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