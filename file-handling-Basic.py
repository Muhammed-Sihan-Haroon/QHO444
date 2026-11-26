#'w': Write
#file = open('test.txt', 'w')
#file.write("Hello World 1\n")
#file.write("Hello World 2\n")
#file.write("Hello World 3\n")
#file.close()

#'r': Read
#file = open('test.txt', 'r')
#print(file.read())
#file.close()

#'r': read by line
# [] = List
# () = Tuples
# {} = Dictionaries
#file = open('test.txt', 'r')
#lines = file.readlines()
#print(lines)
#file.close()

#w : Write multiple
#file = open('test-multi.txt', 'w')
#file.write("File Handling..\n")
#file.writelines(["Java\n","Python\n",".NET"])
#file.close()

# append
#file = open('test-multi.txt', 'a')
#file.write("File Handling sent through Append..\n")
#file.close()

# With open
with open('test-multi.txt', 'r') as file:
    data = file.read()
    print(data)