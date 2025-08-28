# Error Handling Lab
# Asks user for a filename and handles errors if it doesn't exist or can't be read.

def read_file_with_error_handling():
    filename = input("Enter the filename to read: ")
    try:
        with open(filename, "r") as f:
            print("\nFile contents:\n")
            print(f.read())
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print("An unexpected error occurred:", e)


if __name__ == "__main__":
    read_file_with_error_handling()