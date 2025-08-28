# File Read & Write Challenge
# Reads a file, modifies the content, and writes it to a new file.

def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as f:
            content = f.read()

        # Example modification: convert text to uppercase
        modified_content = content.upper()

        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"Modified content has been written to '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except PermissionError:
        print(f"Error: No permission to read '{input_file}' or write '{output_file}'.")
    except Exception as e:
        print("An unexpected error occurred:", e)


if __name__ == "__main__":
    # Example usage
    modify_file("input.txt", "output.txt")