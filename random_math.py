"""
Mikayla Settles-Chambers
CMSC 111
Spring 2026
Assignment 1: Using Maath and Random Libraries
Chat Gpt Assistance
"""
# Import required libraries
import random
import math

def generate_and_calculate():
    """
    Generates 5 random integers between 1 and 100,
    calculates their square roots, and prints results.
    Includes error handling to prevent crashes.
    """
    
    try:
        # Loop 5 times to generate numbers
        for _ in range(5):
            # Generate a random number
            number = random.randint(1, 100)
            
            # Calculate square root
            square_root = math.sqrt(number)
            
            # Print result
            print(f"Number: {number}, Square Root: {square_root}")
    
    except ValueError:
        print("A value error occurred while calculating the square root.")
    
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
generate_and_calculate()