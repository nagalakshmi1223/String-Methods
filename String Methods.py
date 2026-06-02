Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#String Methods
#len()
a="codegnan"
len(a)
8
b="python course"
len(b)
13
c=""
len(c)
0
d="
SyntaxError: unterminated string literal (detected at line 1)
d=" "
len(d)
1
#count()
a="twinkle twinkle little star'
SyntaxError: unterminated string literal (detected at line 1)
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle)
        
SyntaxError: unterminated string literal (detected at line 1)
a.count("twinkle")
        
2
a.count("l")
        
4
a.count(" ")
        
3
#find a string
        
a="python"
        
a.find("h")
        
3
a.find("n")
        
5
a="hello"
        
a.find("l")
        
2
a.find("k")
        
-1
#escape sequences
        
#\n -->new line
        
#\t -->tab space
        
a="name\nmailid\nmobileno"
        
print(a)
        
name
mailid
mobileno
b="name:naga\nmailid:nagalakshmi.batchanaboina2gmail.com\nage:22\tmobileno:9949056580
        
SyntaxError: unterminated string literal (detected at line 1)
b="name:naga\nmailid:nagalakshmi.batchanaboina2gmail.com\nage:22\tmobileno:9949056580"
        
print(b)
        
name:naga
mailid:nagalakshmi.batchanaboina2gmail.com
age:22	mobileno:9949056580
#replace
        
a="wait until you succeed"
        
a.replace("wait,work")
        
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a.replace("wait,work")
TypeError: replace() takes at least 2 positional arguments (1 given)
a.replace("wait","work")
        
'work until you succeed'
b="wait wait until you succeed"
        
b.replace("wait","work"2)
        
SyntaxError: invalid syntax. Perhaps you forgot a comma?
b.replace("wait","work",2)
        
'work work until you succeed'
b.replace("wait","work",1)
        
'work wait until you succeed'
b.replace("wait","work",3)
        
'work work until you succeed'
#upper
        
a="code"
        
a.upper()
        
'CODE'
b="PYTHON"
        
a.upper()'CODE'
        
SyntaxError: invalid syntax
#lower
        
b="PYTHON"
        
b.lower()
        
'python'
c="naga"
        
c.upper("n")
        
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    c.upper("n")
TypeError: str.upper() takes no arguments (1 given)
c.capitalize()
        
'Naga'
c.title()
        
'Naga'
d="python class"
        
d.title()
        
'Python Class'
d.capitalize()
        
'Python class'
a="hello"
        
a.isupper()
        
False
a.islower()
        
True
a.isdigit()
        
False
a.isalpha()
        
True
b="hello world"
        
b.isalpha()
        
False
b="helloworld"
        
b.isalpha()
        
True
d=45678
        
d.isdigit()
        
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
d="12345"
        
d.isdigit()
        
True
a="naga5678"
        
a.isalnum()
        
True
b="naga@5678"
        
b.isalnum()
        
False
#alnum=alphabets and numbers
        
a="python"
        
a.startswith("p")
        
True
a.startswith("y")
        
False
a.endswith("h")
        
False
>>> a.endswith("n")
...         
True
>>> #strip()
...         
>>> #lstrip() , rstrip()
...         
>>> a="          Naga        "
...         
>>> a.strip()
...         
'Naga'
>>> a.lstrip()
...         
'Naga        '
>>> a.rstrip()
...         
'          Naga'
>>> #strip == to remove the spaces
...         
>>> #split = to seperate the strings in a sentence
...         
>>> a="python java c c++"
...         
>>> a.split()
...         
['python', 'java', 'c', 'c++']
>>> b="pythonjava"
...         
>>> b.split()
...         
['pythonjava']
>>> ['pythonjava']
...         
['pythonjava']
>>> c="i am learning python course"
...         
>>> c.split()
...         
['i', 'am', 'learning', 'python', 'course']
