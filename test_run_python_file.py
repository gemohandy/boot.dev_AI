from functions.run_python_file import run_python_file

print("Testing calculator with no inputs: ")
print(run_python_file("calculator", "main.py"))
print("Testing calculator with input '3 + 5'")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("Running calculator tests")
print(run_python_file("calculator", "tests.py"))
print("Running file outside working directory")
print(run_python_file("calculator", "../main.py"))
print("Running nonextistent file")
print(run_python_file("calculator", "nonexistent.py"))
print("Running text file")
print(run_python_file("calculator", "lorem.txt"))