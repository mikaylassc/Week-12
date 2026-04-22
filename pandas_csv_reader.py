"""
Mikayla Settles-Chambers
CMSC-111
Spring 2026
Week 12 - Assignment 2
AI Usage: Chat GPT - 5.3
"""
# Import pandas library
import pandas as pd

def read_and_display_csv(file_name):
    """
    Reads a CSV file using pandas and displays its contents,
    along with the number of rows and columns.
    """

    try:
        # Read the CSV file into a DataFrame
        df = pd.read_csv(file_name)

        # Print the DataFrame
        print("\nDataFrame Contents:\n")
        print(df)

        # Get number of rows and columns
        rows, columns = df.shape

        # Print row and column count
        print(f"\nRows: {rows}")
        print(f"Columns: {columns}")

    except FileNotFoundError:
        print("Error: The file was not found. Make sure 'data.csv' exists.")

    except pd.errors.EmptyDataError:
        print("Error: The file is empty.")

    except pd.errors.ParserError:
        print("Error: There was a problem parsing the CSV file.")

    except Exception as e:
        print(f"Unexpected error: {e}")


def main():
    # File name to read
    file_name = "data.csv"

    # Call function
    read_and_display_csv(file_name)


# Run the program
if __name__ == "__main__":
    main()