
# 1. Write a file
with open("student.txt", "w") as file:
    file.write("Name: Atika\n")
    file.write("Age: 20\n")
    file.write("Course: BS Computer Science\n")

print("File created successfully!")

# 2. Read a file
with open("student.txt", "r") as file:
    print(file.read())

# 3. Append data
with open("student.txt", "a") as file:
    file.write("University: Air University\n")

# 4. Read one line
with open("student.txt", "r") as file:
    print(file.readline())

# 5. Read all lines
with open("student.txt", "r") as file:
    print(file.readlines())

# 6. Check if file is closed
print("File closed:", file.closed)



# 1. Write Mode (w)
with open("student.txt", "w") as file:
    file.write("Name: Atika\n")
    file.write("Course: BSCS\n")
    file.write("Marks: 90\n")

print("Write mode completed!")


# 2. Read Mode (r)
with open("student.txt", "r") as file:
    print("\nRead Mode:")
    print(file.read())


# 3. Append Mode (a)
with open("student.txt", "a") as file:
    file.write("Grade: A\n")

print("Append mode completed!")


# 4. Read and Write Mode (r+)
with open("student.txt", "r+") as file:
    print("\nRead and Write Mode:")
    print(file.read())
    file.write("Status: Passed\n")


# 5. Write and Read Mode (w+)
with open("student2.txt", "w+") as file:
    file.write("Welcome to Python ki daiwi")
    file.write("\nhello heres I am learning python today ")
    file.seek(0)
    print("\nWrite and Read Mode:")
    print(file.read())
    


# 6. Exclusive Creation Mode (x)
try:
    with open("newfile.txt", "x") as file:
        file.write("This is a new file.")
    print("\nFile created successfully!")

except FileExistsError:
    print("\nFile already exists!")


# 7. Append and Read Mode (a+)
with open("student.txt", "a+") as file:
    file.write("Department: Computer Science\n")
    file.seek(0)  #moves the file pointer to the beginning.
    print("\nAppend and Read Mode:")
    print(file.read())



