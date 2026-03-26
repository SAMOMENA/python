#are sequence of characters that are used to store and represent text-based data in programming
#creating a string
first_name="Ligma"
last_name="Bols"
#concatenating strings +
full_name=first_name+" "+last_name
print(full_name)
#string formatting
age=30
print(f"my name is {first_name} and I am {age} years old")
#string methods upper(), lower(), title(), find(), replace()
message="ligmaballs"
print(message.upper())
print(message.lower())
print(message.title()) #capitalizes the first letter of each word
print(message.find("e"))#returns the index of the first occurence of the specified value
print(message.replace("world", "Python"))#replaces the specified value with another value
#length of a string
print(len(message))
#slicing a string
course="Python programming"
print(course[0:6])
print(course[0:3])
print(course[:6])#start of the string to 6
print(course[7:])#7 to the end of the string
print(course[::2])#every second character
text="fullstack"
#full
#stack
#fullsta
#escape characters
#\n-moves the text to a new line
print("hello \nthis is python")
#\t- adds a tab space
print("Name:\tOduor")
#\'- adds a single quote
print('It\'s a nice day')
#\"- adds a double quote
print("SHe said \"hello\" to me")
#\\- adds a backslash
print("THis is a backslash\\")
#"Don't jus play on your phone program it"-Barack Obama
#She said "I love pyhton programming"

