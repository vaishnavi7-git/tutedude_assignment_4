try:
    # Open and read the file
    file = open("sample.txt", "r")

    # Print the content line by line
    for line in file:
        print(line, end="")

    # Close the file
    file.close()

except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")