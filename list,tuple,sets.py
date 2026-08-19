Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #list[]
>>>   a=[2,2.5,'singam',7+8j,True,False]
...   
SyntaxError: unexpected indent
>>> a=[2,2.5,'singam',7+8j,True,False]
>>> a
[2, 2.5, 'singam', (7+8j), True, False]
>>> type(a)
<class 'list'>
>>> b=8.9
>>> type(b)
<class 'float'>
>>> c=[8.9]
>>> type(c)
<class 'list'>
>>> #append
>>> a.append('singam2')
>>> a
[2, 2.5, 'singam', (7+8j), True, False, 'singam2']
>>> a.append('singam3','singam4')
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.append('singam3','singam4')
TypeError: list.append() takes exactly one argument (2 given)
a.append(['singam3','singam4'])
a
[2, 2.5, 'singam', (7+8j), True, False, 'singam2', ['singam3', 'singam4']]
#extend()
b=['kakinada','rajmundry','bhimavaram']
b.extend(['tanuku','atili'])
b
['kakinada', 'rajmundry', 'bhimavaram', 'tanuku', 'atili']
#insert()
c=('singam','singam2','singam4')
c.insert(2,"singam3")
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    c.insert(2,"singam3")
AttributeError: 'tuple' object has no attribute 'insert'
c.insert("3,singam3")
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    c.insert("3,singam3")
AttributeError: 'tuple' object has no attribute 'insert'
c.insert(2,"singam3")
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    c.insert(2,"singam3")
AttributeError: 'tuple' object has no attribute 'insert'
c.insert("2,singam3")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    c.insert("2,singam3")
AttributeError: 'tuple' object has no attribute 'insert'
c.insert(1,"singam3")
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    c.insert(1,"singam3")
AttributeError: 'tuple' object has no attribute 'insert'
#index()
a=['hi','hello','how']
a.index('how')
2
b=a.copy()
b
['hi', 'hello', 'how']
b.clear
<built-in method clear of list object at 0x000001631DFCC640>
b.clear()
b
[]
a.clear()
a
[]
#sort()
a=['jackfruit','dragonfruit','blueberry']
a.sort()
a
['blueberry', 'dragonfruit', 'jackfruit']
b=[1,6,15,84,62,15,83]
b.sort()
b
[1, 6, 15, 15, 62, 83, 84]
#reverse
a.reverse()
a
['jackfruit', 'dragonfruit', 'blueberry']
a
['jackfruit', 'dragonfruit', 'blueberry']
a=['jackfruit','dragonfruit','blueberry']
a.reverse()
a
['blueberry', 'dragonfruit', 'jackfruit']
b=[21,56,89,91]
b.reverse()
b
[91, 89, 56, 21]
#pop()
a=['singam','singam2','singam3','singam4]
   
SyntaxError: unterminated string literal (detected at line 1)
a=['singam','singam2','singam3','singam4']
   
a.pop()
   
'singam4'
a.pop(2)
   
'singam3'
a
   
['singam', 'singam2']
a.pop('singam')
   
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    a.pop('singam')
TypeError: 'str' object cannot be interpreted as an integer
#remove()
   
a.remove('singam')
   
a
   
['singam2']
#len
   
a=['popstickal','parota','halim']
   
len(a)
   
3
b='halim'
   
len(b)
   
5
c=['halim']
   
len(c)
   
1
#count()
   
a.count()
   
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    a.count()
TypeError: list.count() takes exactly one argument (0 given)
a='creambun'
   
a.count('creambun')
   
1
#tuple()
   
a=(3,3.5,'singam',7+8j,True,False)
   
print(a)
   
(3, 3.5, 'singam', (7+8j), True, False)
type(a)
   
<class 'tuple'>
#len()
   
len(a)
   
6

a.count("singam")
   
1
a.index(3.5)
   
1
#sets{}
   
a={5,5.8,'singam',7+8j,True,False}
   
a
   
{False, True, 'singam', 5, 5.8, (7+8j)}
type(a)
   
<class 'set'>
b=0,2,0,5,9,7,3,0,7,}
SyntaxError: unmatched '}'
b={0,2,0,5,9,7,3,0,7}
b
{0, 2, 3, 5, 7, 9}
#subset
a={2,5,,6,7,8,9}
SyntaxError: invalid syntax
a={2,5,6,7,8,9}
b={5,6,8,9}
a.issubset(b)
False
b.issubset(a)
True
#superset
a={1,2,6,8,9}
b={6,8,9}
a.issuperset(b)
True
b.issuperset(a)
False
#union()
a={1,2,3,4,5,6,7,8}
b={6,7,8,9,10,11}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
#intersection
a={1,2,3,4,5,6,7}
b={3,4,5,6,}
a.intersection(b)
{3, 4, 5, 6}
b.intersection(a)
{3, 4, 5, 6}
#update()
a={1,3,5,8,9}
b={3,5,9}
a.update(b)
a
{1, 3, 5, 8, 9}
a
{1, 3, 5, 8, 9}
b
{9, 3, 5}
#difference
a={3,4,5,6,7,8,9,}
b={8,9,10,11,12,13}
a.difference(b)
{3, 4, 5, 6, 7}
b.difference(a)
{10, 11, 12, 13}
#symmetricdifferernce()
a={10,20,30,40,50}
b={50,60,70}
a.symmetric_difference(b)
{70, 40, 10, 20, 60, 30}
#difference_update()
a={1,2,3,4,5,6}
b={5,6,7,8,9}
a.difference_update(a)
a
set()
b.difference(a)
{5, 6, 7, 8, 9}
b.difference_update(a)
b
{5, 6, 7, 8, 9}
a
set()
b
{5, 6, 7, 8, 9}
#intersection_update()
a={1,2,3,4,5,6}
b={4,5,6,7,8}
a.intersection_update(b)
a
{4, 5, 6}
b.intersection_update(a)
b
{4, 5, 6}
#symmetricdifference_update()
a={5,6,7,8,2,6}
b={7,6,8,9,4,}
a.symmetric_difference_update(a)
a
set()
a.symmetric_difference_update(b)
a
{4, 6, 7, 8, 9}
b.symmetric_difference_update(a)
b
set()
#pop()
a={1,2,3}
a.pop()
1
a.pop(2)
Traceback (most recent call last):
  File "<pyshell#155>", line 1, in <module>
    a.pop(2)
TypeError: set.pop() takes no arguments (1 given)
a.pop(3)
Traceback (most recent call last):
  File "<pyshell#156>", line 1, in <module>
    a.pop(3)
TypeError: set.pop() takes no arguments (1 given)
a.remove(2)
a
{3}
#copy()
a={1,2,3,4}
b=a.copy()
b
{1, 2, 3, 4}
a.clear()
a
set()
#add()
b=set()
b.add(20)
b
{20}
c=[]
c.append(20)
c
[20]
#len count index
a={1,3,4,5}
len(a)
4
a.count(4}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
a.count(4)
Traceback (most recent call last):
  File "<pyshell#176>", line 1, in <module>
    a.count(4)
AttributeError: 'set' object has no attribute 'count'
a.index(5)
Traceback (most recent call last):
  File "<pyshell#177>", line 1, in <module>
    a.index(5)
AttributeError: 'set' object has no attribute 'index'
#disjoint()
a={1,2,3,4,5}
b={6,7,8,9}
a.isdisjoint(b)
True
#insert()
b=['black','blue','gold']
b.insert(1,'blue')
b.inser(1,'white')
Traceback (most recent call last):
  File "<pyshell#185>", line 1, in <module>
    b.inser(1,'white')
AttributeError: 'list' object has no attribute 'inser'. Did you mean: 'insert'?
b.insert(1,'white')
b
['black', 'white', 'blue', 'blue', 'gold']
