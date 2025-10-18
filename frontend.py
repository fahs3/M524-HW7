# ************************************************************ HEADER ************************************************************ #
# - Assignment 5

# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: main.py

# ************************************************************ REFERENCED MATERIAL *********************************************** #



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

    def __init__(self) -> None:
        self.__fetch_size = 0 #defining number of times to fetch
        if sys.gettrace() is not None:
            print("Debugging Active")
            self._debug = True
        else:
            self._debug = False

    def __del__(self):
        if self._debug is True:
            print(f"UI Object ID {id(self)} deleted.")

    def get_code(self, prompt):
        input_val = input(prompt).strip().upper()
        if input_val == "E":
              gc.collect() #running garbage collector.
              print("Application is being terminated")
              sys.exit(0)
        elif input_val == "R":
            self.main_UI()
        else:
             return input_val
        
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

    def main_UI(self):
        print("Choose vector or matrix multiplication\n" \
        "(V) Vector Multiplication\n" \
        "(M) Matrix Multiplication\n" \
        "(E) Exit application\n" \
        "(R) Reset (Resets UI, goes back to main UI)")

        self._fetch_code = self.get_code("Enter choice here: ").upper()
        self.main_fetch(self._fetch_code)

    def sister_UI(self):
        print("Output provided. Indicate if polar output desired:\n" \
        "(Y) yes\n" \
        "(N) no\n" \
        "(E) exit\n")

        _fetch_code = self.get_code("Enter choice here: ")
        print("The output polar matrix is: \n")
        for row in self.sister_fetch(_fetch_code):
            print(f"{row}")

    def main_fetch(self, _fetch_code):
        ask = "null"
        try:
            match _fetch_code:
                case "V":
                    ask = f"Enter vector element"
                    mrows = int(self.get_input("Enter element size of vector: "))
                    mcols = 1

                case "M":
                    ask = f"Enter matrix element"
                    mrows = int(self.get_input("Enter row size of matrix: "))
                    mcols = int(self.get_input("Enter col size of matrix: "))

                    if mrows == 1 or mcols == 1:
                        print("Incorrect use of matrices, use vectors instead.")
                        self.main_UI()

                case _:
                    print("Invalid selection, try again.")
                    self.main_UI()

            self.fetch_size = mrows*mcols
            self.val_list = [None for _ in range(2)]
            self.get_complexvals(mcols, mrows, ask)

        except IndexError:
            print(f"Your fetch size {self.__fetch_size} is insufficient, try again.")
            self.main_UI()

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
                print("Erasing old values and going back to main menu.")
                self.main_UI()

    def get_complexvals(self, mcols, mrows, ask):
        if ask != "null" and self.fetch_size > 0:
            for fetch_i in range(0, 2):
                input_matrix = [[0 for _ in range(mcols)] for _ in range(mrows)]

                for row_i in range(0, mrows):
                        for col_i in range(0, mcols):
                            real_v = self.get_input(f"{ask} {fetch_i+1}, row {row_i+1}, column {col_i+1} real: ")
                            im_v = self.get_input(f"{ask} {fetch_i+1}, row {row_i+1}, column {col_i+1} imaginary: ")
                            input_matrix[row_i][col_i] = backend.ComplexNumber(real_v, im_v)

                self.val_list[fetch_i] = input_matrix

# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.

def main():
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

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    #Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
            input("\nPress Enter to exit...")
    except EOFError:
        pass