# error_handling_lab.py

# Ask the user for a filename
filename = input("Enter the filename you want to open: ")

try:
    # Try opening the file in read mode
    with open(filename, "r") as f:
        content = f.read()
        print("\n📄 File contents:\n")
        print(content)

except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' was not found.")

except PermissionError:
    print(f"❌ Error: You don’t have permission to read '{filename}'.")

except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
