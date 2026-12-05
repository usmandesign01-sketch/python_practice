'''
1.1 Introduction to Program:
A computer program is a collection of instruction that performs a specific task when executed by a computer.
A computer requires programs to function. A computer program is usually written by a computer programmer in
a programing language.

1.2 Programming languages:
We have three basic languages

    1. Machine language: Machine language is the language understood by a computer. It's difficult to understand,
    but it is the only thing that the computer can work with. All programs and programming languages eventually
    generate or run programs in machine language. Machine language include binary digits (0s and 1s), hexadecimal
    and local decimal.

    2. Assembly Language: An assembly language is a line of text translate into a single machine instruction.
    Assembly Language is expressed in a more human readable form then the binary instruction and names are allowed
    for memory locations, registers, operations etc. For example: ADD [result],[coursework],[exam]. It is processor-
    dependent, since it basically translate the Assembler's mnemonics directly into the commands a particular CPU
    understands, on a one-to-one basics.

    3. High level Languages: are programming languages that are designed to allow humans to write computer program
    and interact with a computer system without having to have specific knowledge of the processor or hardware that the protgram will run on.
    High-level languages use command words and Syntax which reflects everyday languages, which makes them easier to learn and use. High-level
    languages also offers the programmer development tools such as libraries and built-in functions

'''

# 1.3 Introduction to Algorithm
'''
Answer: An algorithm is a procedure used for solving a problem. Algorithm act as an exact list of instructions that conduct 
specified actions step by step in either hardware or software based routines.

'''

# 1.4 Difference between Compiler and Interpretere
'''
Compiler: A compiler is a translator that produce an output of low-language (like an assembly or machine language) by taking an input of
high-level langueges. It is basically a computer program used to transform code written in a programming language into machine code (human readable
code to a binary 0 and 1 bits language for a computer processor to understand). The computer then processes the machine code for performing the
corresponding tasks.
    . Compiler check alltypes of errors, limits, and ranges. Thus, it's more intelligent.
    . The run time of its program is longer, and it occupies more memory.

Interpreter: it is a program that functions for the translation of programming language into a understandable one. It is a computer program used
for converting high-level program statements into machine code. It includes pre-compiled code. source, and scripts.

    . An interpreter translates only one statement at a time of the program.
    . They create an exe of the programming language before the program runs.
'''

# 1.5 Introduction to Python
# What is Python?
'''
Python is a popular programming language. It was created by Guido van Rossum, and released in 1991.
It is used for:
    . Web Develobment (server-side)
    . Software development
    . Mathematics
    . System scripting

What can Python do
    . Python can be used on a server to create web applications
    . Python can be used alongside software to create workflows.
    . Python can connect to database systems. It can also read and modify files
    . Python can be used to handle big data and perform complex mathematics.
    . Python can be used for rapid prototyping, or for production-ready software development.
Why Python
    . Python works on different platforms (window, Man, Linux, Rasberry Pi, etc)
    . Python syntax is like English language . For example : print("HELLO, World") 
    . Python has syntax that allows developers to write programs with fewer lines than some other programming languages.
    . Python runs on an interpreter system, meaning that code can be executed as soon as it is written. This mean that prototyping
    can be very quick.
    . Python can be treated in a procedural way, an object-oriented way or a functional way.

Python syntax compared to other programming languages
    . Python was designed for readability, and has some similarities to the English language with influence from mathematics.
    . Python uses new line to complete a command, as opposed to other programming languages which often use semicolons or parentheses.
    . Python relies on indentation, using whitespace, to define scope; such as the scope of loops, functions and classes. Other programming
    languages often use curly-brackets for this purpose.
'''

# Downloading and Installation of Python IDE (PyCharm)
'''
Many PCs and Macs will have python already installed. To check if you have python installed on a Windows PC, search in the start bar for
python or run the following command line (cmd.exe)'''
# C:\user\YourName>python-v
'''If no python version found on your system you have to downlaod the Python from official website visit to this link through Google
https://www.python.org/downloads.
To download the PyCharm IDE you need to go online for the website https://www.jetbrains.com/pycharm/downlaod and select PyCharm community IDE.
The PyCharm IDE will help us writing code, running our app, adding new libraries etc. easily.
'''

# 1.7 Anatomy of Python Program
'''
Basically, a Python program consists of individual statements, which in the simplest case take up exaclty one line in the source code. 
For example, the following statement prints text on the screen:
print("Hello, World")
Some statements can be divided into a statement header and a statement body, where the body can contain further statements:
Statement header:
 Statement....
 Statement....
In a real Python program, this may look something like this:
    if x>0:
        print("x is greater than 10")
        print("Second line!")

The affiliation of the body to the header is specified in Python by a colon at teh end of the statement header and by a deeper indentation
of the statement body. Indentation can be done using both tabs and spaces, though you are will advised not to mix the two. We recommend an
indentation depth of four spaces each. Python differs here from many common programming languages, where the mapping of the statement header 
and statement body is achieved by curly brackets or keywords like begin and end.
Python is an interpreted programming language, this means that as a developer you write python (.py) files in a text editor and then put thsoe
files into the python interpreter executed. The way to run a python file is like this on the command line:'''
# C:\User\Your Name<python helloworld.py
'''
Where "helloworld.py" is the name of your python file. Let's write our first python file, called helloworld.py which can be done in any text editor

'''
# 1.8 Guidline for creating Script
'''Importance of Indentation: Indentation refers to the spaces at the beginning of a code line. Where in other programming languages the 
indentation in code is for readabily only, the indentation in Python is very important. Python uses indentation to indicate a block of code.
example : if 5>2:
          print("5 is greater")
python will through error if you skip the indentation.

Correct program will be:
if 5>2:
    print("5 is greater")
Now python will print (5 is greater )

The number of spaces is up to you as a programmer, the most common use is four, but it has to be at least one. You have to use the same number
of spaces in the same block of code, otherwise Python will give you an error.
Python Comments: Comment can be used to explain Python code. Comments can be used to make the code more readable. Comments can be used to prevent execution when testing code.
You can create comment by using #. Comments starts with a #, and Python will ignore them: e.g.
# This is comment
print("HI")

There are also another type of comments which is called Multi-line comments. Multi-line comment start with typing six time qoute ''''''. At the
center start writing anything and it will work better. e.g
'''
# Hi, My name is Usman Khan

# ******************************************************************************************************************************

# 1.9 Programming Errors
'''Programming errors means an error that occurs during the developent or encoding of a computer program, software, or application, which would,
when in operation, result in a malfunction or incorrect operation of a computer system.
Syntax errors
A syntax error occurs when the code given does not follow the syntax rules of the programming languages. Example include:
    . Misspelling a statement, eg writting pint instead of print
    . Using a variable before it has been declared
    . Missing brackets, eg opening a bracket, but not closing it
    . A program can't run if it has syntax errors. Any such errors must be fixes first

Logic Errors
A logic error is an error in the way a program works. The program can run but does not do what it is expected to do. Can be caused by
    . incorrectly using logical operators, eg expecting a program to stop when the value of a variable reaches 5, but using <5 instead <= 5
    . incorrectly using Boolean Operators
    . unintentionally creating a situation where an infinite loop may occur
    . incorrectly using brackets in calculations
    . unintentionally using the same variable name at different points in the program for different purposes
    . using incorrect program design
    . unlike a syntax error, a logic error does not function as expected from running. The program will run, but not function as expected

Runtime errors
A runtime error is an error that takes place during the running of a program. An example is writing a program that tries to access the sixth
item in an array that only contains five items.  A runtime error is likely to crash the program.
Note: A program with a syntax error will not run. A program with a logic error will run but it will not perform as expected.
'''

# 1.10 Variable and Operators
'''
1.10.1 Variables
Variables are containers for storing data values. A Python variable is a reserved memory location to store values. In other words, a variable
in a python program gives data to the computer for processing. Every value in Python has a datatype. Different data tyesp in Python are Number,
List, Tuple, Strins, Dictionary, etc

1.10.2 Variables Names
    . A variables can have a short name (like x and y) or a more descriptive name (age, name, total-number). Rules for Python varialbes:
        . A variable name must start with a letter or the underscore character
        . A variable name can not be start with a number. For example 5 = "usman"
        . A variable name can only contain alpha-numeric characters and underscore (A-z, 0-9, and _)
        . Variable name are case-sensitive (age, Age and AGE are three different variables)
        . A variable name can not be any of the Python keywords. E.g. myvar = "john"
'''

# Multi Words Variable Names
