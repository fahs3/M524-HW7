# ************************************************************ HEADER ************************************************************ #
# - Assignment 5: Making UI for ComplexNumber class and allowing user to enter inputs, handling exceptions, demonstrating garbage collection.

# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: backend.py

# - Purpose: The backend code for the program.

# - Description: has 2 classes: a debugger_wrapper base class which causes other derived classes to inherit the __getattribute__() method
# which wraps every method used in a try/ except block for error handling. This method also prints the error and the method name so that if an
# error occurs, the user understands which method was the culprit. This class also checks if debugging is active using sys.gettrace() and sets a
# object attribute _debug to True if it is. The __del__() method has an if block which checks if this attribute is True, and only if so
# prints which objects were deleted in the garbage collection process.

# ************************************************************ REFERENCED MATERIAL *********************************************** #

# ChatGPT used for:
# A.) For understanding how to generalize the matrix multiplication code to any matrix size instead of 2x2 in previous assignment.
# B.) To understand how to implement try/except in all methods using  __getattribute__(). Later on realized that I may have been able
# to use a decorator, but this works. I used AI to understand how to save the method name run (using the decorator @functools) and print an 
# error message with its name if it failed along with the error code.
# C.) To get which Python dunder method is called when an object is deleted by garbage collector __del__().
# D.) To understand how to check if debugger attached using sys.gettrace().
# E.) To understand how __getattribute__() works to provide a safe method call, and how to implement the try/except block in it and print
# statements in it.

# ************************************************************ DEPENDENCIES ****************************************************** #
import math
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

    # Class: debugger_wrapper
    # Arguments: none
    # Logic: A base class used to derive the other classes in backend and frontend from. Contains __getattribute__ method
    # which is used to wrap every method run in a try except block to print errors if present. If no errors, prints that the method was
    # run successfully.

class debugger_wrapper:

    # Method: __init__(self)
    # Arguments: none
    # Returns: nothing
    # Logic: uses if statement to check if sys.gettrace() indicates that debugging is present
    # If it is, prints the debugging active statement and sets the attribute _debug to True.

    def __init__(self) -> None:
        if sys.gettrace() is not None or 'debugpy' in sys.modules:
            print("Debugging Active")
            self._debug = True
        else:
            self._debug = False

    # Method: __del__(self)
    # Arguments: none
    # Returns: nothing
    # Logic: destructor method in base class, which checks if the _debug attribute is True.
    # If it is, prints when the object ID is deleted.

    def __del__(self):
        if self._debug is True:
            print(f"ComplexNumber Object ID {id(self)} deleted.")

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

class ComplexNumber(debugger_wrapper):

    # Method: __init__(self, real, im)
    # Arguments: self, real, im
    # Returns: nothing
    # Logic: constructor method inside the class which uses input values on the real and imaginary number, 
    # sets it to attributes in the instance. __ means case mangled in python, will add the class name before the 
    # variable name so cannot call the exact variable name. There is a check for if a NaN value is passed, and if 
    # so it will raise a value eror and exit the program, otherwise the object will be successfully initialized.
    # Initializes debug attribute in the ComplexNumber object based on if the gettrace function shows debugging active.

    def __init__(self, real, im) -> None:
        if sys.gettrace() is not None or 'debugpy' in sys.modules:
            print("Debugging Active")
            self._debug = True
        else:
            self._debug = False
            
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
    
    # Methods: __add__(complex_num1, complex_num2)
    # Arguments: complex_num1, complex_num2
    # Returns: ComplexNumber(real_sum, im_sum)
    # Logic: Uses 2 complex number objects and adds them by breaking them down into their 
    # real and imaginary parts using the read method then doing addition based on 
    # standard procedures for two complex numbers. Returns a new ComplexNumber object with the results of the operation done.

    def __add__(complex_num1, complex_num2):
        real_sum = complex_num1.read[0] + complex_num2.read[0]
        im_sum = complex_num1.read[1] + complex_num2.read[1]
        return ComplexNumber(real_sum, im_sum)
    
    # Methods: __sub__(complex_num1, complex_num2)
    # Arguments: complex_num1, complex_num2
    # Returns: ComplexNumber(real_diff, im_diff)
    # Logic: Uses 2 complex number objects and substracts them by breaking them down into their 
    # real and imaginary parts using the read method then doing substraction based on 
    # standard procedures for two complex numbers. Returns a new ComplexNumber object with the results of the operation done.

    def __sub__(complex_num1, complex_num2):
        real_diff = complex_num1.read[0] - complex_num2.read[0]
        im_diff = complex_num1.read[1] - complex_num2.read[1]
        return ComplexNumber(real_diff, im_diff)
    
    # Methods: __mul__(complex_num1, complex_num2)
    # Arguments: complex_num1, complex_num2
    # Returns: ComplexNumber(mul_complexnum_real, mul_complexnum_im)
    # Logic: Uses 2 complex number objects and multiplies them by breaking them down into their 
    # real and imaginary parts using the read method then doing multiplication based on 
    # standard procedures for two complex numbers. Returns a new ComplexNumber object with the results of the operation done.
    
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
    # matrices with the ComplexNumber type and returns the multiply_matrix with new ComplexNumber objects
    # inside from the matrix multiplication process. Meant to take in symmetric matrices of any size.

    @staticmethod
    def complexmatrix_multiplication(matrix1, matrix2):
        _row_matrix1 = len(matrix1)
        _col_matrix1 = len(matrix1[0])
        _row_matrix2 = len(matrix2)
        _col_matrix2 = len(matrix2[0])

        multiply_matrix = [[ComplexNumber(0,0) for _ in range(_col_matrix2)] for _ in range(_row_matrix1)]
        
        if _col_matrix1 != _row_matrix2:
            raise ValueError("Matrices dimensions do not allow multiplication, re-enter inputs.")
        else:
            for i in range(_row_matrix1):
                for j in range(_col_matrix2):
                    for k in range(_col_matrix1):
                        multiply_matrix[i][j] = multiply_matrix[i][j] + (matrix1[i][k] * matrix2[k][j])

        return multiply_matrix
    
    # Method: vector_multiplication(v1, v2)
    # Arguments: v1, v2
    # Returns: v_mult
    # Logic: Obtains the length of the vector, creates an empty vector to store the element multiplication.
    # Uses for loop to go through each element of the vector, multiply them, and store them to v_mult. 
    # ComplexNumber type object in the 2D list, use the str() overwritten method, then 
    # return the matrix with complex number strings instead of objects for printing in the terminal.
    
    @staticmethod
    def vector_multiplication(v1, v2):
        v_len = len(v1)
        v_mult = [[0] for _ in range(v_len)]

        for index in range(0, v_len):
            v_mult[index][0] = (v1[index][0])*(v2[index][0])
        return v_mult
    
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