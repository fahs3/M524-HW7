# ************************************************************ HEADER ************************************************************ #
# - Assignment 3: Creation of a new ComplexNumber type, addition, multiplication, and 2x2 matrix multiplication.

# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: main.py

# - Purpose:

# - Description: Main program source code, which uses a class called ComplexNumber. In this class there are different methods to create a new
# type ComplexNumber object, and perform addition, multiplication on 2 objects as well as use these previously written methods to do matrix
# multiplication on a 2x2 matrix of ComplexNumber type objects. The main() function inputs 2 prescribed matrices and 2 self chosen matrices, and
# stores them in a 2D list with type ComplexNumber objects. It calls on the matrix multiplication method to give the result of multiplying the 2 sets of matrices
# with each other, and prints the input matrices as well as the result of the calculation.

# ************************************************************ REFERENCED MATERIAL *********************************************** #

#ChatGPT used for:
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

# ************************************************************ DEPENDENCIES ****************************************************** #
import sys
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
    # Logic: constructor method inside the class which uses input values on the real and imaginary number, sets it to attributes in the instance.
    # Determines the complex number using the real and imaginary values, and sets it to a __complex_num attribute. __ means case mangled in python, will add
    # the class name before the variable name so cannot call the exact variable name.
    # There is a check for if a NaN value is passed, and if so it will raise a value eror and exit the program, otherwise the object will be successfully
    # initialized.

    def __init__(self, real, im) -> None:

        if math.isnan(real) or math.isnan(im):
            raise ValueError("A NaN value cannot be provided in the input for either im or real numbers.")
            sys.exit(1)

        else:
            self.__real_num = real
            self.__im_num = im
            self.__complex_num = real + im*1j

    # Method: read(self)
    # Arguments: none
    # Returns: nothing
    # Logic: reads the imaginary number and real number attributes inside the object and returns it along with the complex number.
    
    @property
    def read(self):
        return self.__real_num, self.__im_num, self.__complex_num

    # Method: complex_addition(complex_num1, complex_num2)
    # Arguments: complex_num1, complex_num2
    # Returns: ComplexNumber(_real_sum, _im_sum)
    # Logic: Uses 2 complex number objects and adds them by breaking them down into their real and imaginary parts using the read method
    # then summing them and creating a new ComplexNumber object with the summations of the real and imaginary values.
    # @staticmethod decorateor allows you to define an object inside a class in python that doesnt depend on any object - does not need
    # a self parameter.

    @staticmethod
    def complex_addition(complex_num1, complex_num2):
        real_num_list = [complex_num1.read[0], complex_num2.read[0]]
        im_num_list = [complex_num1.read[1], complex_num2.read[1]]
        real_sum = sum(real_num_list)
        im_sum = sum(im_num_list)
        return ComplexNumber(real_sum, im_sum)
    
    # Method: complex_multiplication(complex_num1, complex_num2)
    # Arguments: complex_num1, complex_num2
    # Returns: ComplexNumber(multiplied_complex_num_real, multiplied_complex_num_im)
    # Logic: Uses 2 complex number objects and multiplies them by breaking them down into their real and imaginary parts using the read method
    # then using the complex number multiplication formula and creating a new ComplexNumber object with the obtained the real and imaginary values of the
    # multiplied complex number.

    @staticmethod
    def complex_multiplication(complex_num1, complex_num2):
        real_num_list = [complex_num1.read[0], complex_num2.read[0]]
        im_num_list = [complex_num1.read[1], complex_num2.read[1]]
    
        multiplied_complex_num_real = (real_num_list[0]*real_num_list[1] 
                                   - im_num_list[0]*im_num_list[1])
        
        multiplied_complex_num_im = (im_num_list[0]*real_num_list[1]
                                      + real_num_list[0]*im_num_list[1])
            
        return ComplexNumber(multiplied_complex_num_real, multiplied_complex_num_im)
    
    # Method: complexmatrix_multiplication(matrix1, matrix2)
    # Arguments: matrix1, matrix2
    # Returns: multiply_matrix
    # Logic: Uses the prior defined complex_multiplication and complex_addition methods (@staticmethod so can be used without an instance) to multiply
    # 2 2x2 matrices with the ComplexNumber type and returns the multiply_matrix with new ComplexNumber objects inside from the matrix multiplication process.

    @staticmethod
    def complexmatrix_multiplication(matrix1, matrix2):
        _matrix_size = len(matrix1)
        multiply_matrix = [[float('nan') for _ in range(_matrix_size)] for _ in range(_matrix_size)]
        
        for i in range(_matrix_size):
            for j in range(_matrix_size):
                multiply_matrix[i][j] = ComplexNumber.complex_addition((ComplexNumber.complex_multiplication(matrix1[i][0],matrix2[0][j])),
                                                                       ComplexNumber.complex_multiplication(matrix1[i][1], matrix2[1][j]))
        return multiply_matrix
    
    # Method: return_literalmatrix(matrix)
    # Arguments: matrix
    # Returns: litmatrix
    # Logic: Uses the cell in row and row in matrix python functionality to obtain each ComplexNumber type object in the 2D list, use the read getter,
    # then return the matrix with complex numbers instead of objects for printing in the terminal.

    @staticmethod
    def getlitmatrix(matrix):
        litmatrix = [[cell.read[2] for cell in row] for row in matrix]
        return litmatrix

# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.

def main():
    # Setting up initial matrices based on required examples, then creating ComplexNumber objects with real and imaginary numbers
    # as inputs.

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
    
    print(f"The input matrix 1 provided set is: \n {input_litmatrix1[0]}\n{input_litmatrix1[1]}\n")
    print(f"The input matrix 2 provided set is: \n {input_litmatrix2[0]}\n{input_litmatrix2[1]}\n")
    print(f"The multiplication matrix for matrix 1 and 2 is: \n {output_litmatrix1[0]}\n{output_litmatrix1[1]}\n")

    matrix3 = [[ComplexNumber(0,1), 
                 ComplexNumber(0, 2)],
                 [ComplexNumber(0,3),
                  ComplexNumber(1,4)]]
    
    matrix4 = [[ComplexNumber(1,0), 
                 ComplexNumber(2, 0)],
                 [ComplexNumber(3,0),
                  ComplexNumber(4,1)]]
    
    multiply_matrix_2 = ComplexNumber.complexmatrix_multiplication(matrix3, matrix4)

    matrix_list_2 = [matrix3, matrix4, multiply_matrix_2]

    input_litmatrix3, input_litmatrix4, output_litmatrix2 = [ComplexNumber.getlitmatrix(matrix) for matrix in matrix_list_2]

    
    print(f"The input matrix 3 provided set is: \n {input_litmatrix3[0]}\n{input_litmatrix3[1]}\n")
    print(f"The input matrix 4 provided set is: \n {input_litmatrix4[0]}\n{input_litmatrix4[1]}\n")
    print(f"The multiplication matrix for matrix 3 and 4 is: \n {output_litmatrix2[0]}\n{output_litmatrix2[1]}\n")

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    #Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
            input("\nPress Enter to exit...")
    except EOFError:
        pass