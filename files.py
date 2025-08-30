def main():
    # Input filename (no error handling required here yet)
    filename = input("Enter the filename to read: ")

    # Read the file
    with open(filename, "r") as infile:
        content = infile.read()

    # Modify the content (convert to uppercase for example)
    modified_content = content.upper()

    # Write modified version to a new file
    output_filename = "modified_" + filename
    with open(output_filename, "w") as outfile:
        outfile.write(modified_content)

    print(f"✅ Modified file created: {output_filename}")


if __name__ == "__main__":
    main()

## ** Program: Ask the user for a filename & handle errors**
def main():
    try:
        filename = input("Enter the filename to read: ")

        # Try opening the file
        with open(filename, "r") as infile:
            content = infile.read()

        print("✅ File read successfully!")
        print("--- File Content ---")
        print(content)

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the name and try again.")
    except PermissionError:
        print("❌ Error: Permission denied. Cannot open this file.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


if __name__ == "__main__":
    main()
