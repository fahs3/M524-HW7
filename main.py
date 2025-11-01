# ************************************************************ HEADER ************************************************************ #
# - Assignment 6: Exploring Usefulness and Application of Different Collection Types in Python

# - Name: Faheem Saeed
# - Student ID: 18133158
# - File Name: main.py

# - Purpose: The main code for the program, which implements a printer_cmds class to instantiate objects with attributes
# for content, user, priority, and status. Instantiated objects stored in list, dict, stack, queue, doubly linked list and
# retreived and printed to show value of different collection types.

# - Description: The main code for the program, which implements the printer_cmds for storing content, user, priority, 
# and status of a print in an object. Has various methods to print items to the terminal in different fonts, print the object's 
# attributes appropriately on the terminal. Stores the instantiated objects in different collections: list (in order of creation),
# dictionary (according to user), queue (according to priority), nodes for doubly linked list, and stack for
# print history. Retreives the object in each collection and prints the attributes using the method in printer_cmds
# for appropriate formatting. Stack print_history gets appended when a print occurs, and when the print_history method is called
# using the pop method prints out the last entered object (LIFO). Used to print last 3 jobs in print history.

# ************************************************************ REFERENCED MATERIAL *********************************************** #

# ChatGPT used for:
# A.) Corrections on my logic for how to implement a doubly linked list and traversing based on https://www.w3schools.com/python/python_dsa_linkedlists.asp
# B.) For understanding how to implement libraries related to text formatting (Colorama),
# random choices (random), generate fake text (faker), queues (deque).
# C.) For understanding how to retreive information using FIFO and LIFO methods for queue and stack (pop() & pop.left())
# D.) As a code reviewer to catch and correct errors.
# E.) To correct errors in implemented match case usage
# F.) To understand how to implement storage of multiple objects per key for a dictionary using lists.
# G.) To understand how to implement node storage of printjob objects in the create_users_prints()
# method.

# ************************************************************ DEPENDENCIES ****************************************************** #
from collections import deque as dq
from faker import Faker
import random
import os
from colorama import Fore, Style, init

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

# Class: node
# Arguments: none
# Logic: Initializes the attributes in a node object for a doubly linked list (pointer to previous node, next node, and the
# data in the node.) Has a staticmethod traverse_ll which has logic for traversing the doubly linked list to retreive a node at any
# given location wrt to head or tail.

class node:

    # Method: __init__(self, printjob)
    # Arguments: self, printjob
    # Returns: nothing
    # Logic: initializes a created node object with the next, prev node pointer attributes and the printjob data.

    def __init__(self, printjob):
        self.printjob = printjob
        self.next = None
        self.prev = None

    # Method: traverse_ll(head, node_val, reverse=False)
    # Arguments: head, node_val, reverse=False/True
    # Returns: node_current.printjob
    # Logic: Traverses the doubly linked list to the desired node either from the head or tail
    # based on the reverse bool value. If reverse set to True, uses while loop to go all the way
    # to the last node, then traverses back using the prev pointer attributes in the node.
    # Else, uses the next attribute in the head node to move to the desired node, and then returns the printjob object.

    @staticmethod
    def traverse_ll(head, node_val, reverse=False):
        node_current = head
        val = 0

        if reverse:
            while node_current.next:
                node_current = node_current.next

            while node_current and val < node_val:
                node_current = node_current.prev
                val+=1

        while node_current and val < node_val:
            node_current = node_current.next
            val+=1

        if node_current:
            return node_current.printjob
        
        else:
            return None

# Class: printer_cmds()
# Arguments: none
# Logic: Implements an object representing a printjob, storing user, priority, content, status of the print.
# has different static methods to autogenerate new text, format printed text to terminal, storing items in
# collections to be outputted, how to print an instance's attributes, and how to retreive and print
# items in the various collections (dict, stack, queue, list, doubly linked list)

class printer_cmds():

    __user_list = ["Jason", "Clara", "Stephanie", "Mark"]
    __priority_list = ["L", "M", "H"]
    __status_list = ["W", "D"]
    __new_instance_index = 5

    # Method: __init__(self, name, content, priority, status)
    # Arguments: self, name, content, priority, status
    # Returns: nothing
    # Logic: initializes a created printer_cmds() object with the inputted parameters 
    # representing a printjob object.

    def __init__(self, name, content, priority, status) -> None:
        self.name = name
        self.content = content
        self.priority = priority
        self.status = status

    # Method: create_users_prints()
    # Arguments: none
    # Returns: __printjob_list, __HP_que, __MP_que, __LP_que, __print_dict, __node_head
    # Logic: goes through the user list and for each user, will print that creating new printer_cmds() objects
    # Uses the __new_instance_index class variable to determine how many printjob objects per user (5).
    # for loop generates text, instantiates objects, and stores them in priority queues based on priority
    # selected (randomly selected.) Stores items in dictionary according to user in objects, and list
    # according to created order. Returns all the created collections with stored printjob objects.

    @staticmethod
    def create_users_prints():
        printer_cmds.shout_cmds("CREATING NEW INSTANCES OF PRINT JOBS FOR USERS IN USER LIST")

        __printjob_list = [0 for _ in range(len(printer_cmds.__user_list)*printer_cmds.__new_instance_index)]
        __HP_que = dq()
        __MP_que = dq()
        __LP_que = dq()
        __print_dict = {}
        __printjob_index = 0
        __node_head = None
        __prev_node = None

        for user_index in range(0,len(printer_cmds.__user_list)):
            printer_cmds.shout_cmds(printer_cmds.__user_list[user_index])

            for val in range(0, printer_cmds.__new_instance_index):
                content = printer_cmds.generate_content()
                priority = random.choice(printer_cmds.__priority_list)
                printer_cmds.disp_text(f"{val+1}, CONTENT: {content}, PRIORITY: {priority}")
                printjob = printer_cmds(printer_cmds.__user_list[user_index], content, priority, printer_cmds.__status_list[0])
                
                __printjob_list[__printjob_index] = printjob
                __printjob_index+=1

                new_node = node(printjob)

                if __node_head is None:
                    __node_head = new_node
                else:
                    __prev_node.next = new_node
                    new_node.prev = __prev_node
                
                __prev_node = new_node

                match priority:
                     case "H":
                          __HP_que.append(printjob)
                     case "M":
                          __MP_que.append(printjob)
                     case "L":
                          __LP_que.append(printjob)

                if printer_cmds.__user_list[user_index] not in __print_dict:
                    __print_dict[printer_cmds.__user_list[user_index]] = [printjob]

                else:
                    __print_dict[printer_cmds.__user_list[user_index]].append(printjob)
            
        return __printjob_list, __HP_que, __MP_que, __LP_que, __print_dict, __node_head

    # Method: generate_content()
    # Arguments: none
    # Returns: text
    # Logic: uses the faker library to instantiate a fake object, then uses its method to print
    # autogenerated 20 chars.

    @staticmethod
    def generate_content() -> None:
        fake = Faker()
        text = fake.text(20)
        return text
    
    # Method: print_format(printjob)
    # Arguments: printjob
    # Returns: nothing
    # Logic: Static method (does not need self), which prints the instance of the object out in the
    # correct format, with name, content, priority. Uses the disp_text method to format the font.

    @staticmethod
    def print_format(printjob) -> None:
        printer_cmds.disp_text(f"PRINT BY {printjob.name}: {printjob.content}, PRIORITY: {printjob.priority}")

    # Method: print_content(collection, print_history)
    # Arguments: collection, print_history
    # Returns: nothing
    # Logic: uses match case to check type of collection passed, based on which has different logic
    # for how to print objects inside the collection. For the list, prints the 3rd object inside, since
    # a list is indexible, whereas a queue/ stack cannot be traversed through index in nature, depending
    # on programming nature. For dictionary, prints the 1st users printjob objects. For the queue,
    # prints all items in the high priority queue list. For a node, prints the node itself.

    @staticmethod
    def print_content(collection, print_history) -> None:
         selected_key = printer_cmds.__user_list[0]
         
         match collection:
            case list():
                printer_cmds.shout_cmds("\n PRINTING 3RD ITEM IN ORDER OF CREATION AND STORAGE INTO PRINT LIST")
                printjob = collection[2]
                printer_cmds.print_format(printjob)
                print_history.append(printjob)

            case dict():
                printer_cmds.shout_cmds(f"\n PRINTING DICTIONARY FOR {selected_key}")
                for printjob in collection[selected_key]:
                    printer_cmds.print_format(printjob)
                    print_history.append(printjob)

            case dq():
                printer_cmds.shout_cmds("\n DEQUEUING ITEMS IN ORDER ADDED AND PRINTING FOR HIGH PRIORITY QUEUE")
                while collection:
                    printjob = collection.popleft()
                    printer_cmds.print_format(printjob)
                    print_history.append(printjob)

            case _:
                    printjob = collection
                    printer_cmds.print_format(printjob)
                    print_history.append(printjob)

    # Method: print_history(print_history)
    # Arguments: print_history
    # Returns: nothing
    # Logic: retreives last 3 print jobs stored in print_history stack, using print_history.pop() and
    # printer_cmds.print_format(printjob) for 3 pops in a for loop.

    @staticmethod
    def print_history(print_history) -> None:
        printer_cmds.shout_cmds("\n LISTING LAST 3 PRINT JOBS IN PRINT HISTORY STACK")

        for hist_index in range(1,4):
            printjob = print_history.pop()
            printer_cmds.disp_text(f"{hist_index} MOST RECENT PRINT:")
            printer_cmds.print_format(printjob)

    # Method: disp_text(text)
    # Arguments: text
    # Returns: nothing
    # Logic: prints text inputted using Colorama library's Style and Fore to make it magenta (for text)

    @staticmethod
    def disp_text(text) -> None:
         print(Fore.MAGENTA + f"{text}")

    # Method: shout_cmds(text)
    # Arguments: text
    # Returns: nothing
    # Logic: prints text inputted using Colorama library's Style and Fore to make it lightgreen and bold

    @staticmethod
    def shout_cmds(text) -> None:
         print(Style.BRIGHT + Fore.LIGHTGREEN_EX + f"{text}")

# ************************************************************ MAIN FUNCTION ************************************************** #

# Function: main()
# Arguments: none
# Returns: nothing, only shows the parameters on the terminal window.
# Logic: first obtains all the collections with printer_cmd objects from the static method printer_cmd.create_user_prints().
# Then passes the collections of interest for printing in the static method printer_cmds.print_content which determines
# retreival method and printing requirements based on collection type. Lastly, prints the 3rd last node in the doubly linked
# list by inputting the node.traverse_ll() method in the printer_cmds.print_content to pass the object in the 3rd last node.

def main():
    init(autoreset=True)
    printjob_list, HP_que, MP_que, LP_que, print_dict, node_head = printer_cmds.create_users_prints()
    print_history = []

    printer_cmds.print_content(print_dict, print_history)
    printer_cmds.print_content(printjob_list, print_history)
    printer_cmds.print_content(HP_que, print_history)
    printer_cmds.print_history(print_history)

    printer_cmds.shout_cmds("\n PRINTING ITEM IN 3RD LAST NODE (FROM TAIL) OF DOUBLY LINKED LIST:")
    printer_cmds.print_content(node.traverse_ll(node_head, 2, reverse=True), print_history)

# ************************************************************ SCRIPT TO RUN MAIN FUNCTION ************************************************** #

# Running the main function if this program is directly excecuted.
if __name__ == "__main__":
    main()

    # Code for requiring enter to exit to keep terminal window open, as suggested by TA for prior assignment.
    try:
            input("\nPress Enter to exit...")
    except EOFError:
        pass 