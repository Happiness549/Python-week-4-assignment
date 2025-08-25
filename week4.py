# File Read & Write with Error Handling

try:
    # Ask the user for the filename
    filename = input("Enter the filename to read: ")

    # Try opening the file
    with open(filename, "r") as infile:
        content = infile.read()

    # Modify content (example: make uppercase + reverse order)
    modified_content = content.upper()[::-1]

    # Create new file name
    new_filename = "modified_" + filename

    # Write the modified content to the new file
    with open(new_filename, "w") as outfile:
        outfile.write(modified_content)

    print(f" File processed successfully! Modified content saved to {new_filename}")

# Handle common errors
except FileNotFoundError:
    print(" Error: The file was not found.")
except PermissionError:
    print(" Error: You don’t have permission to read this file.")
except Exception as e:
    print(f" An unexpected error occurred: {e}")
