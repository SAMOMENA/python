#open(filename, mode)
#mode can be r(read), w(write), a(append)
#to write to a file, we need to open it in write mode
#If the file does not exist, it wil be created
#If the file already exists, it will be overwritten
#To write to a file, we use the write() method
x=open("deepseek.txt","w")
x.write("This is python file handling")
x.close()
#To read from a file, we need to open it in read mode
#To read contents of a file, we use the read() method
y=open("deepseek.txt", "r")
print(y.read())
y.close()
#append- add content to an existing file without overwriting it
#open it in append mode
z=open("deepseek.txt", "a")
z.write("\nYou ever heard of deez")
z.close()
#To read the contents of a file again
y=open("deepseek.txt", "r")
print(y.read())
y.close()
