from functions.write_file import write_file

print("Results of 'lorem.txt': ")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print("Results of 'pkg/morelorem.txt': ")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print("Results of '/tmp/temp.txt': ")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))