# ==============================================================================
# WELCOME TO THE PYTHON BEGINNER TUTORIAL!
# ==============================================================================
# This program is designed to be read top-to-bottom.
# The code itself, along with these comments, will teach you the basics of Python.
# You can run this program to see the output of the concepts being taught!

import os  # Importing a standard Python library
import my_module  # Importing our custom module from the same directory
import tutorial2  # Importing our custom module from the same directory
# ------------------------------------------------------------------------------
# 1. COMMENTS
# ------------------------------------------------------------------------------
# As you can see, lines starting with a hash symbol (#) are comments.
# Python ignores them when running the code. They are used to explain the code.

"""
This is a multi-line string, often used as a multi-line comment or a docstring.
Docstrings are typically used to explain what a function or class does.
"""


def learn_variables_and_types():
    print("--- Variables and Types ---")
    # --------------------------------------------------------------------------
    # 2. VARIABLES & DATA TYPES
    # --------------------------------------------------------------------------
    # In Python, you don't need to declare a variable's type explicitly.
    # You just assign a value to a name.

    # Integer (whole numbers)
    my_age = 25

    # Float (decimal numbers)
    my_height = 5.9

    # String (text)
    my_name = "Alice"

    # Boolean (True or False)
    is_learning = True

    print(f"My name is {my_name}, I am {my_age} years old.")
    print(f"Height: {my_height}, Learning Python: {is_learning}\n")


def learn_operators():
    print("--- Operators ---")
    # --------------------------------------------------------------------------
    # 3. OPERATORS
    # --------------------------------------------------------------------------

    # Arithmetic Operators
    addition = 5 + 3  # 8
    subtraction = 10 - 2  # 8
    multiplication = 4 * 2  # 8
    division = 16 / 2  # 8.0 (Division always returns a float)
    modulo = 17 % 9  # 8 (Remainder of 17 divided by 9)
    power = 2**3  # 8 (2 to the power of 3)

    print(f"Math results: {addition}, {division}, {power}")

    # Comparison Operators (Return True or False)
    is_equal = 5 == 5  # True
    is_not_equal = 5 != 3  # True
    is_greater = 10 > 5  # True

    # Logical Operators
    logic_and = True and False  # False
    logic_or = True or False  # True
    logic_not = not True  # False

    print(f"Logic results: {is_equal}, {logic_and}, {logic_or}\n")


def learn_control_flow():
    print("--- Control Flow (If / Else) ---")
    # --------------------------------------------------------------------------
    # 4. IF / ELIF / ELSE STATEMENTS
    # --------------------------------------------------------------------------
    # Control flow allows your program to make decisions.

    weather = "raining"

    if weather == "sunny":
        print("Let's go to the park!")
    elif weather == "raining":
        print("Don't forget your umbrella!")
    else:
        print("I'm not sure what the weather is like, better stay inside.")

    print()


def learn_loops():
    print("--- Loops (While & For) ---")
    # --------------------------------------------------------------------------
    # 5. LOOPS
    # --------------------------------------------------------------------------

    # While Loop: repeats as long as a condition is True
    print("Counting with a while loop:")
    counter = 1
    while counter <= 3:
        print(f"Count: {counter}")
        counter += 1  # This is the same as counter = counter + 1

    # For Loop: usually used to iterate over a sequence (like a list or a range)
    print("Counting with a for loop:")
    for i in range(1, 4):  # range(1, 4) gives numbers 1, 2, 3 (stops before 4)
        print(f"i is: {i}")

    print()


def learn_arrays_and_lists():
    print("--- Arrays / Lists ---")
    # --------------------------------------------------------------------------
    # 6. ARRAYS (LISTS IN PYTHON)
    # --------------------------------------------------------------------------
    # In Python, the most common "array" structure is called a List.
    # Lists can hold multiple items of different types, in a specific order.

    fruits = ["Apple", "Banana", "Cherry"]

    # Accessing items by their index (starting at 0)
    print(f"The first fruit is {fruits[0]}")

    # Adding an item to the end of the list
    fruits.append("Date")
    print(f"Fruits after adding Date: {fruits}")

    # Iterating (looping) over a list
    print("Looping through fruits:")
    for fruit in fruits:
        print(f"- {fruit}")

    print()


# ------------------------------------------------------------------------------
# 7. FUNCTIONS
# ------------------------------------------------------------------------------
# Functions are blocks of reusable code. You define them using 'def'.
# We have been using functions above! Here is another example with arguments.


def greet_user(name):
    """This function greets a user by their name."""
    return f"Hello, {name}! Welcome to Python."


# ------------------------------------------------------------------------------
# 8. CLASSES AND OBJECTS
# ------------------------------------------------------------------------------
# Python is an Object-Oriented language. Classes act as blueprints for creating objects.


class Animal:
    # The __init__ method initializes the object's properties when it is created.
    def __init__(self, species, sound):
        self.species = species
        self.sound = sound

    # A method is a function inside a class.
    def make_sound(self):
        print(f"The {self.species} goes '{self.sound}'!")


def learn_dictionaries():
    print("--- Dictionaries (Hash Maps) ---")
    # --------------------------------------------------------------------------
    # 9. DICTIONARIES
    # --------------------------------------------------------------------------
    # Dictionaries store key-value pairs, similar to Hash Maps or JSON objects.
    user = {"name": "Alice", "role": "Admin", "age": 30}
    print(f"User Name: {user['name']}")

    # Adding a new key-value pair
    user["active"] = True

    # Iterating over a dictionary
    for key, value in user.items():
        print(f"  {key}: {value}")
    print()


def learn_list_comprehensions():
    print("--- List Comprehensions ---")
    # --------------------------------------------------------------------------
    # 10. LIST COMPREHENSIONS (Pythonic loops)
    # --------------------------------------------------------------------------
    # A concise way to create lists. Extremely common in idiomatic Python!
    numbers = [1, 2, 3, 4, 5]

    # Pythonic way to map and filter:
    squares = [n * n for n in numbers]
    even_squares = [n * n for n in numbers if n % 2 == 0]

    print(f"Original: {numbers}")
    print(f"Squares: {squares}")
    print(f"Even Squares: {even_squares}\n")


def learn_exception_handling():
    print("--- Exception Handling ---")
    # --------------------------------------------------------------------------
    # 11. TRY / EXCEPT (Error Handling)
    # --------------------------------------------------------------------------
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        print(f"Caught an error: {e}")
    finally:
        print("This 'finally' block always runs, error or not.\n")


def learn_args_kwargs(*args, **kwargs):
    # --------------------------------------------------------------------------
    # 12. *args AND **kwargs (Variable Arguments)
    # --------------------------------------------------------------------------
    # *args collects positional arguments into a tuple.
    # **kwargs collects keyword arguments into a dictionary.
    print("--- *args and **kwargs ---")
    print(f"args (tuple): {args}")
    print(f"kwargs (dict): {kwargs}\n")


def learn_type_hinting(name: str, age: int) -> str:
    # --------------------------------------------------------------------------
    # 13. TYPE HINTING (Modern Python)
    # --------------------------------------------------------------------------
    # Python is dynamically typed, but type hints help IDEs and static analysis
    # tools (like mypy) catch bugs early. Crucial for large codebases!
    return f"{name} is {age} years old."


def learn_imports():
    print("--- Imports and Modules ---")
    # --------------------------------------------------------------------------
    # 14. IMPORTS AND MODULES
    # --------------------------------------------------------------------------
    # We imported 'os' (standard library) and 'my_module' (custom file) at the top.

    # Using standard library
    current_dir = os.getcwd()
    print(f"Current working directory: {current_dir}")

    # Using our custom module
    greeting = my_module.say_hello_from_module()
    print(greeting)

    helper = my_module.ModuleHelper()
    helper.do_work()
    print()


def learn_decorators():
    print("--- Decorators ---")
    # --------------------------------------------------------------------------
    # 15. DECORATORS
    # --------------------------------------------------------------------------
    # Decorators wrap a function, modifying its behavior.
    # They are extensively used in frameworks (like @app.route in Flask).

    def my_decorator(func):
        def wrapper():
            print("Something is happening BEFORE the function is called.")
            func()
            print("Something is happening AFTER the function is called.")

        return wrapper

    @my_decorator
    def say_whee():
        print("Whee!")

    say_whee()
    print()


def learn_context_managers():
    print("--- Context Managers ---")
    # --------------------------------------------------------------------------
    # 16. CONTEXT MANAGERS (The 'with' statement)
    # --------------------------------------------------------------------------
    # Context managers ensure resources are properly cleaned up (e.g., closing a file)
    # even if an exception occurs inside the block.

    # Creating a temporary file just to demonstrate
    file_name = "test_file.txt"

    # The 'with' block automatically calls file.close() when done.
    with open(file_name, "w") as file:
        file.write("Hello, Context Manager!")

    # Read it back
    with open(file_name, "r") as file:
        content = file.read()
        print(f"Read from file: {content}")

    # Clean up the file
    if os.path.exists(file_name):
        os.remove(file_name)
    print()


def learn_virtual_environments():
    print("--- Virtual Environments ---")
    # --------------------------------------------------------------------------
    # 17. VIRTUAL ENVIRONMENTS
    # --------------------------------------------------------------------------
    # This isn't code you run here, but a concept you need to know.
    info = """    Python packages (like requests, numpy) are typically installed via 'pip'.
    If you install them globally, different projects might conflict if they need 
    different versions of the same package.

    Virtual Environments (venv) solve this by creating an isolated environment per project.
    
    Terminal Commands:
    1. Create:     python -m venv venv_name
    2. Activate:   
       - Windows:  .\\venv_name\\Scripts\\activate
       - Mac/Linux: source venv_name/bin/activate
    3. Install:    pip install package_name
    4. Deactivate: deactivate"""
    print(info)


# ==============================================================================
# MAIN EXECUTION
# ==============================================================================
# It's a common pattern to put the main code block under this if statement.
# This ensures the code only runs if the file is executed directly.
print("Technically, code doesn't have to be inside the IF to execute. this works too\n")
if __name__ == "__main__":
    print("Starting Python Tutorial...\n")

    # Calling the functions we defined above
    learn_variables_and_types()
    learn_operators()
    learn_control_flow()
    learn_loops()
    learn_arrays_and_lists()

    # Calling a function that returns a value
    greeting = greet_user("Student")
    print("--- Functions ---")
    print(greeting + "\n")

    # Creating objects from the Animal class
    print("--- Classes and Objects ---")
    dog = Animal("Dog", "Woof")
    cat = Animal("Cat", "Meow")

    dog.make_sound()
    cat.make_sound()
    print()

    # --- NEW CONCEPTS ---
    learn_dictionaries()
    learn_list_comprehensions()
    learn_exception_handling()

    # Calling with random positional and keyword arguments
    learn_args_kwargs(1, 2, 3, status="active", user_id=99)

    print("--- Type Hinting ---")
    print(learn_type_hinting("Bob", 45) + "\n")

    # --- MORE ADVANCED CONCEPTS ---
    learn_imports()
    learn_decorators()
    learn_context_managers()
    learn_virtual_environments()

    # --- ADDING NEW CONCEPTS ---
    tutorial2.learn_constants()
    tutorial2.learn_enumerations()
    tutorial2.learn_records()

    print("\nTutorial Complete! Happy Coding!")
