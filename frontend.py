# ************************************************************ HEADER ************************************************************ #
# - Assignment 5: Making UI for ComplexNumber class and allowing user to enter inputs, handling exceptions, demonstrating garbage collection.

# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: frontend.py

# - Purpose: The frontend UI for the program.

# - Description: The frontend UI has a main UI and a sister UI method. The main UI checks if the user wishes to input a matrix or vector.
# Then it asks for the input values from the user. If all the correct inputs are provided, it will print the output matrix/vector. Then the
# sister UI runs, and it asks if the user wishes to convert the output to polar form. If inputted yes, does this. Uses various wrappers around 
# input as defensive programming to check fetch_codes are valid. Uses base class setup in backend.py to inherit the __getattribute__() method 
# to do try/except on all method calls and output safe runs or errors as error messages. Has other exception handling try/ except blocks to do exception
# handling. Garbage collection is disabled from automatically running at the start of the main() function, and is only invoked when the user exits the program
# by entering E.

# ************************************************************ REFERENCED MATERIAL *********************************************** #

# ChatGPT used for:
# A.) To understand which dunder method is called when objects are deleted during the garbage
# collection process (__del__(self)).
# B.) To understand how to implement the name for the object being deleted during the garbage collection process.
# C.) To obtain the libraries for strip(), upper() to make sure the user input does not have any whitespace and is
# in uppercase.
# D.) To understand how to encourage the garbage collector with gc.collect().
# E.) To understand how to exit the program using sys.exit().
# F.) To understand how to convert the string input to a literal value using ast.literal_eval().
# G.) To understand the differences between ValueError, SyntaxError, and TypeError exceptions.
# H.) To understand how to match case iterable.
# F.) To understand how to implement recursion in methods using return self.method(), to allow the code
# the code to run normally.
# G.) To understand how to implement dict to map keys with values to reduce redundancy in code - instead of multiple print
# statements.
# H.) As a code reviewer to catch errors.

# ************************************************************ DEPENDENCIES ****************************************************** #
import sys
import backend
import gc
import ast
import tracemalloc

# ************************************************************ GLOBAL VARIABLES ************************************************** #

# No global variables present.

# ************************************************************ MAIN CLASS & METHOD DEFINITIONS ************************************** #

class program_UI(backend.debugger_wrapper):

    # Method: __init__(self)
    # Arguments: none
    # Returns: nothing
    # Logic: uses if statement to check if sys.gettrace() indicates that debugging is present
    # If it is, prints the debugging active statement and sets the attribute _debug to True.
    # Overrides the base class __init__ method as it stores a self.__fetch_size attribute as well.

    def __init__(self) -> None:
        self.__fetch_size = 0 #defining number of times to fetch
        if sys.gettrace() is not None or 'debugpy' in sys.modules:
            self._debug = True
        else:
            self._debug = False

    # Method: __del__(self)
    # Arguments: none
    # Returns: nothing
    # Logic: copied destructor method from base class, but modifies print statement to indicate UI object deletion.

    def __del__(self):
        if self._debug is True:
            print(f"UI Object ID {id(self)} deleted.")

    # Method: get_code(self, prompt)
    # Arguments: prompt
    # Returns: input_val
    # Logic: wraps input function to add other functionality - changing lowercase to uppercase.
    # If input is E, runs the garbage collector, prints that the application is being terminated,
    # and exits the program. If input is R, will reset the UI to go to the main UI section of the frontend.
    # If input is anything else, will return the input_val.

    def get_code(self, prompt):
        input_val = input(prompt).strip().upper()
        if input_val == "E":
            self.garbage_collect()
            exit_code = input("Enter Y to confirm exit: ").strip().upper()
            if exit_code == "Y":
                print("Terminating application instance.")
                sys.exit(0)
                return
            else:
                return self.get_code(prompt)
        elif input_val == "R":
            self.main_UI()
        else:
             return input_val
        
    # Method: garbage_collect(self)
    # Arguments: none
    # Returns: none
    # Logic: uses tracemalloc to get memory usage before and after garbage collection.
    # clears the attributes inside the object pointing to the ComplexNumber objects.
        
    def garbage_collect(self):
        bef_c, bef_peak = tracemalloc.get_traced_memory()
        print(f"Memory before system exit: {bef_c} bytes; Peak was {bef_peak} bytes.")
        
        try:
            self.val_list = None
            self.multiply_matrix = None
            self._fetch_code = None
        except AttributeError:
            pass

        gc.collect() #running garbage collector.
        aft_c, aft_peak = tracemalloc.get_traced_memory()
        print(f"Memory after garbage collection: {aft_c} bytes.")

    # Method: get_input(self, prompt)
    # Arguments: prompt
    # Returns: input_val
    # Logic: wraps get_code(prompt) to convert the string output to a Python literal.
    # Checks if the input_val is an int or float, if so returns it. Otherwise, 
    # uses recursion to rerun the get_input(prompt) method again until a valid input is provided.

    def get_input(self, prompt):
        try:
            input_val = ast.literal_eval(self.get_code(prompt))

            if isinstance(input_val, (int, float)):
                return input_val
            else:
                print("int or float not entered, try again.")
                return self.get_input(prompt)
                
        except (ValueError, SyntaxError, TypeError):
            print("Valid number not entered, try again.")
            return self.get_input(prompt)

    # Method: main_UI(self)
    # Arguments: none
    # Returns: none
    # Logic: prints the options for the user to enter to do different things
    # then takes them via the get_code wrapper and if it returns, passes on
    # the self._fetch_code attribute to the self.main_fetch() method.

    def main_UI(self):
        print("Choose vector or matrix multiplication\n" \
        "(V) Vector Multiplication\n" \
        "(M) Matrix Multiplication\n" \
        "(E) Exit application\n" \
        "(R) Reset (Resets UI, goes back to main UI)")

        self._fetch_code = self.get_code("Enter choice here: ").upper()
        self.main_fetch(self._fetch_code)

    # Method: sister_UI(self)
    # Arguments: none
    # Returns: none
    # Logic: sister UI asks used for input on if multiplied value should be converted to polar output.
    # It uses the get_code(prompt) method to ask the user for input choice to ensure that if E or R is entered
    # the UI takes the appropriate steps to exit the program or reset the UI. If Y is entered, it runs the sister_fetch(_fetch_code)
    # method to obtain the polar values and prints it on the screen.

    def sister_UI(self):
        print("Output provided. Indicate if polar output desired:\n" \
        "(Y) yes\n" \
        "(N) no\n" \
        "(E) exit\n")

        _fetch_code = self.get_code("Enter choice here: ")
        print("The output polar matrix is: \n")
        for row in self.sister_fetch(_fetch_code):
            print(f"{row}")

    # Method: main_fetch(self, _fetch_code)
    # Arguments: _fetch_code
    # Returns: none
    # Logic: runs when a fetch code is entered by the user in the main UI, and checks what it is using match case.
    # Appropriately sets the number of rows and columns in each element the user will input. Has defensive programming
    # to check for invalid inputs and return back to the main_UI() method to try again. Makes sure the number of rows and columns
    # is a positive integer. Runs the get_complexvals(mcols, mrows, ask) method to get the real and imaginary values for each element
    # from the user. Has a try and except block to catch errors in the inputted values.

    def main_fetch(self, _fetch_code):
        ask = "null"
        try:
            match _fetch_code:
                case "V":
                    ask = f"Enter vector element"
                    mrows = int(self.get_input("Enter integer element size of vector (dec. rounds down to int): "))
                    mcols = 1

                case "M":
                    ask = f"Enter matrix element"
                    mrows = int(self.get_input("Enter integer row size of matrix (dec. rounds down to int): "))
                    mcols = int(self.get_input("Enter integer col size of matrix (dec. rounds down to int): "))

                    if mrows == 1 or mcols == 1:
                        print("Incorrect use of matrices, use vectors instead.")
                        self.main_UI()

                    elif mrows <=0 or mcols <=0:
                        print("Matrix rows and columns must be positive integers.")

                case _:
                    print("Invalid selection, try again.")
                    self.main_UI()

            self.__fetch_size = mrows*mcols
            self.val_list = [None for _ in range(2)]
            self.get_complexvals(mcols, mrows, ask)

        except (ValueError, TypeError):
            print(f"Invalid sizing entered, please try again.")
            self.main_UI()

    # Method: sister_fetch(self, _fetch_code)
    # Arguments: _fetch_code
    # Returns: none
    # Logic: runs when a fetch code is entered by the user in the sister UI, and checks what it is using match case.
    # If a Y is entered, it sets up a polar_matrix of the same size as the output matrix, and uses a for loop to run the polar_read
    # property method for each ComplexNumber object in the matrix. If the case is anything else (_) will print that it is going back
    # to the main menu, and runs the self.main_UI() method.

    def sister_fetch(self, _fetch_code):
        matrix = self.multiply_matrix
        match _fetch_code.upper():
            case "Y":
                m_cols = len(matrix[0])
                m_rows = len(matrix)
                polar_matrix = [[backend.ComplexNumber(0,0) for _ in range(m_cols)] for _ in range(m_rows)]
                for col_i in range(m_rows):
                    for row_i in range(m_cols):
                        polar_matrix[row_i][col_i] = matrix[row_i][col_i].polar_read
                return polar_matrix
            case _:
                polar_matrix = []
                return polar_matrix

    # Method: sister_fetch(self, _fetch_code)
    # Arguments: _fetch_code
    # Returns: none
    # Logic: runs when a fetch code is entered by the user in the sister UI, and checks what it is using match case.
    # If a Y is entered, it sets up a polar_matrix of the same size as the output matrix, and uses a for loop to run the polar_read
    # property method for each ComplexNumber object in the matrix. If the case is anything else (_) will print that it is going back
    # to the main menu, and runs the self.main_UI() method.

    def get_complexvals(self, mcols, mrows, ask):
        if ask != "null" and self.__fetch_size > 0 and mrows > 0 and mcols > 0:
            for fetch_i in range(0, 2):
                input_matrix = [[0 for _ in range(mcols)] for _ in range(mrows)]

                for row_i in range(0, mrows):
                        for col_i in range(0, mcols):
                            real_v = self.get_input(f"{ask} {fetch_i+1}, row {row_i+1}, column {col_i+1} real: ")
                            im_v = self.get_input(f"{ask} {fetch_i+1}, row {row_i+1}, column {col_i+1} imaginary: ")
                            input_matrix[row_i][col_i] = backend.ComplexNumber(real_v, im_v)

                self.val_list[fetch_i] = input_matrix
        else:
            print("Fetch size is zero or negative - error in setting size of matrix/vector.")
            return self.main_fetch(self._fetch_code)

# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.
# Logic: creates the UI_inst object from the program_UI class. Runs the main_UI() method to get user inputs.
# Depending on the user fetch code entered, will use dict_ops to select which method call in the backend to run
# matrix or vector multiplication. Stores the input vectors/ matrices and output into a list.
# prints it using a for loop and a list to smartly print the right terminology in the print statement.
# returns main() as a recursion to restart the program after the final output is provided, allowing the user to exit
# using the E code setup which shows the memory usage before and after garbage collection.

def main():
    gc.disable() # turning off automatic garbage collection so that program can show memory usage before and after gc.collect().
    tracemalloc.start()
    UI_inst = program_UI()
    UI_inst.main_UI()

    dict_ops = {
         "V":backend.ComplexNumber.vector_multiplication,
         "M":backend.ComplexNumber.complexmatrix_multiplication
    }

    dict_keys = {
        "V":"vector",
        "M":"matrix"
    }

    UI_inst.multiply_matrix = dict_ops.get(UI_inst._fetch_code)(
    UI_inst.val_list[0], UI_inst.val_list[1])
    
    matrix_list = [UI_inst.val_list[0], UI_inst.val_list[1], UI_inst.multiply_matrix]
    input_litmatrix1, input_litmatrix2, output_litmatrix = [backend.ComplexNumber.getlitmatrix(matrix) for matrix in matrix_list]
    
    litmatrix_list = [(f"input {dict_keys.get(UI_inst._fetch_code)} 1 provided is: ", input_litmatrix1),
              (f"input {dict_keys.get(UI_inst._fetch_code)} 2 provided is: ", input_litmatrix2),
              (f"output {dict_keys.get(UI_inst._fetch_code)} provided is: ", output_litmatrix)]

    for name, matrix in litmatrix_list:
        print(f"{name}")
        for rows in matrix:
            print(rows)

    UI_inst.sister_UI()
    gc.collect()

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    #Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
        UI_inst = program_UI()
        program_UI.get_code(UI_inst, "\nEnter E to exit: ")
    except EOFError:
        pass