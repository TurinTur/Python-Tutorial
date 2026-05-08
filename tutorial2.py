from enum import Enum, auto
from dataclasses import dataclass


def learn_constants():
    print("--- Constants ---")
    # --------------------------------------------------------------------------
    # 18. CONSTANTS
    # --------------------------------------------------------------------------
    # Python doesn't have a strict 'constant' keyword like other languages.
    # By convention, we use ALL_CAPS to tell other developers: "Don't change this!"

    PI = 3.14159
    DATABASE_URL = "https://api.example.com/v1"
    MAX_LOGIN_ATTEMPTS = 5

    print(f"The value of PI is {PI}")
    print(f"System will lock after {MAX_LOGIN_ATTEMPTS} attempts.\n")


def learn_enumerations():
    print("--- Enumerations (Enums) ---")
    # --------------------------------------------------------------------------
    # 19. ENUMERATIONS
    # --------------------------------------------------------------------------
    # Enums are used to define a set of named constants. This makes your code
    # more readable and less prone to "magic string" or "magic number" bugs.

    class Status(Enum):
        PENDING = 1
        RUNNING = 2
        COMPLETED = 3
        FAILED = auto()  # auto() automatically assigns the next incrementing value

    current_status = Status.RUNNING

    if current_status == Status.RUNNING:
        print("The process is currently active.")

    print(f"Enum Name: {current_status.name}")  # "RUNNING"
    print(f"Enum Value: {current_status.value}")  # 2
    print()


# ------------------------------------------------------------------------------
# 20. DATA CLASSES (Records)
# ------------------------------------------------------------------------------
# Introduced in Python 3.7, @dataclass is the best way to create "record" types.
# It automatically generates methods like __init__ and __repr__ for you.


@dataclass
class UserRecord:
    id: int
    username: str
    email: str
    is_admin: bool = False  # You can provide default values


def learn_records():
    print("--- Records (Data Classes) ---")
    # Create a new record object
    user1 = UserRecord(101, "jdoe", "john@example.com")

    # Printing a dataclass looks nice automatically!
    print(f"User Data: {user1}")

    # Accessing fields
    print(f"Username is: {user1.username}")

    # Updating a field
    user1.is_admin = True
    print(f"Admin Status updated: {user1.is_admin}\n")
