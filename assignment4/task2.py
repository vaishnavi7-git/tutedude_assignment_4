# Take user input and write it to the file
text = input("Enter text to write to the file: ")

file = open("output.txt", "w")
file.write(text + "\n")
file.close()

print("Data successfully written to output.txt.")

# Take additional input and append it to the file
more_text = input("\nEnter additional text to append: ")

file = open("output.txt", "a")
file.write(more_text + "\n")
file.close()

print("Data successfully appended.")

# Read and display the final content of the file
print("\nFinal content of output.txt:")

file = open("output.txt", "r")
print(file.read())
file.close()