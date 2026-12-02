# Intro Of Lists
Cars = ["Rolls Royles","Hundai","Tata"] # we use large brackets for lists
print(Cars[0]) # we use [0] because we want to print the first string of the list so because in python the index value starts from 0.
print(Cars[-1]) # its a special feature of python lists imagine you have aso large data store in your string and you want to print the last value so we use this [-n]

# Some mixed example using old chapters

name = "lucky"
age = 14
pro_in = "Computer science"
intro = [name, age, pro_in]
print(intro)
print(intro[0])
print(intro[1])
print(pro_in)

# lets modify in lists

bikes = ["Honda","Hero","Yamaha","Suzuki"]
print(bikes)
bikes[3] = "Lucky" # that is use for adding any element into the list in any poision that you want
del bikes[3] # that is use for deleting any elements from the list
print(bikes)

# appending a elements to the list
print("Appending Elements")
books = ['Crash course', 'java', 'old dad poor', 'first light']
print(books)
books.append('science') # that is use for adding elements to the end of the list
print(books)

# Inserting a element
print("Insertin Elements")
movies = ['Ra.one', 'Spider man', 'Avengers', 'Iron man']
print(movies)
movies.insert(1, 'Ramayana')
print(movies)

# Deleting any elements using pop()

students = ['Lucky', 'Sujit', 'Navnit']
refresh = students.pop(1)
print(students)
print(refresh) # that is use to show the specific element from the list and also remove the element

# lets reverse the list by using reversed methon and sort method

numbers = [1,2,4,6,7]
numbers.reverse() # simple reverse
numbers.sort(reverse=True) # deeply reverse
print(numbers)

# lets arrange any numbers into the assending to decending order by using sort

components = ["cpu","apple","banana"]
components.sort()
print(components)

# lets do some interesting work with list 

# Lets learn how to write elements of the list line by line by using for loops

characters = ['adam','hayato','maxim','kelly']
for char in characters: # here we create a variable for runnig loop inside it that prints list element 
    print(char)

# here we learn writing a paragraph using name from the list 

student = ['Lucky','Sujit','Stayam']
for study in student:
    print(f"{study.title()}, He is a good students of all time")
    print(f"Well done!{study.title()}\n") # here we learn how does ai use your name and talk to you

# lets create a numbers list 

num = list(range(1,6)) # here we can number list using these functions that save our time 
print(num)

# lets print squares 1 to any number

n = [] # here we create a empty list for future editing
for value in range(1,20): # here we create a looping variable and we set it numbers printing range
    sq = value**2 # we create a another variable that operates the square functions
    n.append(sq) # we add this into the list
print(n)

# Simple statistic 
ditis = [2,5,7,8,9,1,0,3,4,6]
print(min(ditis)) # that print the smaler value from the list 
print(max(ditis))# it prints the Greater value from the list
# Note:- If we do this in string value then python counts all the leter of the word then print the output min or max

# example 
gtw = ['pawan','hello','gta']
print(max(gtw))

# /// Slicing a List /// #
# imagine you go for a interview and the interviewer tell you i created a 4 element list and i just want to print only the 3 element in squence
# so how can you do 
# you can do it like this
company = ['microsoft', 'tata', 'hero', 'honda', 'msi']
print(company[1:4])

# let do it with another example 

b = []
for i in range(1,300): # here we create a number from 1 to 300
    g = i**3 # we start here for powering up
    h = b.append(g) # here we added all the power numbers to the list
print(b[2:4]) # Now here we slice the list from index value 2 to 4

dfer = [1,2,3,4,5,7,6,8,94,5,4,5,3,2,2,1,345,6]
print(dfer[2:]) # here we type a code for slicing the object from a 2 index position to the end od the list 
print(dfer[:2]) # And here we write this code to print only object before the given index value 

# next step in slicing
# imagine you have peint the numbers at gap of two number 
bht = [1,2,3,4,5,6,7,8,9,0]
print(bht[0:10:2]) # here we use three ratios because the 1st place says to start printing from this position and the second one says that stop printing at this position and the third one says jump after the given place of index position

# How to copy a List in python

food = ["Pizzas", "Burger", "Chhole Bhature"]
friend = food[:] # here we use [:] for copy the food list 
"""
if we do friend = food so if i try to make changes in friend's food so it will alos change the food that one is original list 
"""
friend.append('Momos')
print(food)
print(friend)

# Tuples 

dfe = (2,3,5,6) # in tuple we can't modify the list and the tuple always start and end with samll brackets ()
# But we can do all the list thing Except modifying 
# Like this 
print(dfe[0])

# 2
for dfer in dfe:
    print(dfer)

# lets learn how to find commons items and remove it from the list 
cakes = ['patery','chocolate','starwberry','starwberry']
print(set(cakes))