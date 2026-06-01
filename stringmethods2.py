Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#join()
a="python","java","c"
"".join(a)
'pythonjavac'
" ".join(a)
'python java c'
#formatting
a=10
b=70
print(a+b)
80
print("the sum is",a+b)
the sum is 80
a="vja"
print("the city is =",a)
the city is = vja
b="python"
print("the course is ,b")
the course is ,b
#concatenation
a="java"
b="course"
print(a+" "+b)
java course
fname="tilak"
lname="varma"
print(fname+lname)
tilakvarma
print(fname+" "+lname)
tilak varma
print(fname.title()+" "+lname.title())
Tilak Varma
print(fname+" "+lname).title())
SyntaxError: unmatched ')'
>>> prin(fname+" "+lname).title()
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    prin(fname+" "+lname).title()
NameError: name 'prin' is not defined. Did you mean: 'print'?
>>> print((fname+" "+lname).title())
Tilak Varma
>>> #format method()
>>> a="motu"
>>> b="patlu"
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} hello {}".format(a,b))
hello motu hello patlu
>>> print("hello {}\n hello {}".format(a,b))
hello motu
 hello patlu
>>> #fstring
...  
>>> a="rohit"
>>> b="sharma"
>>> print(f"hello {a}{b}")
hello rohitsharma
>>> print(f"hello {a} {b}")
hello rohit sharma
>>> print(f"hello {a} hello {b}")
hello rohit hello sharma
>>> a=3
>>> b=5
>>> print(f"mul of a number is a and b ",{a}*{b})
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    print(f"mul of a number is a and b ",{a}*{b})
TypeError: unsupported operand type(s) for *: 'set' and 'set'
>>> rint(f"mul of a number is a and b ",a*b)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    rint(f"mul of a number is a and b ",a*b)
NameError: name 'rint' is not defined. Did you mean: 'print'?
>>> print("mul of a number is a and b ",{a}*{b})
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    print("mul of a number is a and b ",{a}*{b})
TypeError: unsupported operand type(s) for *: 'set' and 'set'
rint(f"mul of {a} and {b} ",{a}*{b})
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    rint(f"mul of {a} and {b} ",{a}*{b})
NameError: name 'rint' is not defined. Did you mean: 'print'?
print(f"mul of a number is a and b ",{a}*{b})
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    print(f"mul of a number is a and b ",{a}*{b})
TypeError: unsupported operand type(s) for *: 'set' and 'set'
print("mul of a number is a and b ",a*b)
mul of a number is a and b  15
a=5
b=4
print("the product is {}".format(a*b))
the product is 20
print(f"the product is {a*b}")
the product is 20
c=a*b
print("the product is {}".format(c))
the product is 20
print(f"the product is {c}")
the product is 20
