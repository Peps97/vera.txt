# variables are containers that holds values
# variables are containers in which you determine what they carry 

#variables= values

## Rules in creating variable
# variables cannot be created starting with a digit (e.g 1num)
# variables don't contain spaces rather we use the underscore
# variables are case sensitive (e.g num= 10, Num=10)
# variables cannot be created with special characters(e.g $%@&)
# variables cannot be created with key reserved words(while, True, if, else)

## Data types
#Integer(int) are whole numbers
num = 10

# float are decimal numbers 
num1 = 24.5

# string (str) are text or words
place = "kubwa"
Place  = 'wuse'

# Boolean(True or False)
condition = True

# print function to display the value in a variable
print(num)
print(num1)

## statement concatenation
## multi-line string
details =""" phone details
name: Iphone
Battery: 5000MAH"""

print(details)

##Newline character-\n
statement = "This is a boy \nwhose name is john"
print(statement)

## Escape character(\)
Statement ='it\'s a boy'
print(Statement)

## string concatenation
# string to string
print("Hello" +" "+ "Word")
## string and variable 
word ="World"
print("Hello" + " " +word)

## varaible to variable 
word1 = "Hello"
print(word1 +" " +word)
## string formatting
## Normal string method
Name = "John"
Age = 67 
sentence = " My name is {},who is {} years old"
print (sentence.format(Name,Age)) 

print(f" My name is {Name},who is {Age} years old")

## string method 
Info = "   python is easy"
Info1 = "HAPPY FRIDAY"

print(Info.upper())
print(Info.lower())
print(Info1.capitalize())
print(Info.title())
print(Info.split())
print(Info. strip())
print(Info1.replace("FRIDAY", "THURSDAY"))

## DATA CONVERSION
## Implicit data type conversion: The computer assigns datatype, it automatically assigns a data type to the values and it does that by using what we assign to a variable

NUM =100
print(type(NUM))

## Explicit datatype conversion: This is when we the programmers assigned datatype to the values, we have to tell the computer what data type it is
numb =100
numb2 = "200"
print(numb + int(numb2))
print(numb + float(numb2))

## Assignment operator(=)

##Identity operators ( is, is not)
place1 = "kubwa"
place2 = "kubwa"
print(f"{place1} is {place2} = {place1 is place2}")
print(f"{place1} is not {place2} = {place1 is not place2}")

# if you want to access your power shell
#dir
#cd documents
#mkdir python_class( if you want to create a new folder)
#cd python_class
# python day1.py

## Normal string method
Name =" Perpetual"
Age = 25
city =" Abuja"
setence = "My name is {}, and i am {} years old, I live in {}."
print(sentence.format(Name, Age, city))
## variables
## string formatting
Name = "Perpetual"
Age =  25
City =  "Abuja"
print(f"My name is {Name} and I am {Age} . I live in {City}. ")
#python is high level interpretted programming language, it is an easy language and beginner friendly. We use a text editor to write python
