""" Now we are learning dictionary
here we learn how to store multiple things at one place """

charater_1 = {'name': 'Adam', 'color':'black','age':23} # here we create a dictionary where we add all the charcter ability and information inside this.
# here we write these program that show very abilty and the information of character_1

print(charater_1['name']) # now we write here the variable and [] inside this bracket we have to put only the key not the value 
print(charater_1['color'])

''' let write some sentence using dictionary '''

charater_1 = {'name': 'Adam', 'color':'black','age':23} 

print(f"\nI use {charater_1['color'] + charater_1['name']} in my game")
print(f"his age is {charater_1['age']}")

''' Adding New key-values into the dictionary '''

charater_1 = {'name': 'Adam', 'color':'black','age':23} 

charater_1['x_position'] = 0
charater_1['y_position'] = 34

print(charater_1)

''' Lets modify the dictionary '''

charater_1 = {'name': 'Adam', 'color':'black','age':23}

charater_1['name'] = 'Lucky'# simply do this to modifying the dictioanries
charater_1['color'] = 'red'
print(f"\n{charater_1}")

""" Starting with the empty Dicstionary """

alein_1 = {} # here is an empty dictionary
alein_1['color'] = 'green' # with this method we can easly puyt any item to the dictionary
alein_1['level'] = 6
print(f"\nYour character have this ability: {alein_1}")

# lets do some more activity with this topic inside this chapter

alein_1 = {'color': 'red', 'point': 4}
print(f"\n{alein_1}")
alein_1['color'] = 'yellow'
alein_1['point'] = '7'
print(f"{alein_1}")


""" here we gonna to use if else or you can say that conditional sattements and here also modify the dictionary """
car = {'price': 190000, 'air_bag': 'yes'}
print(f"\nCar specs: {car}")

if car['price'] == 190000:
    air_bag = 'no'
else:
    print('it is luxury car')

car['air_bag'] = air_bag
print(car)

# lets understand it like you are makeing a game

charater_1 = {'name': 'kla' }
print(f"\n{charater_1}")

# lets create a program that change the according to the character name
if charater_1['name'] == 'kla':
    ability = 'fist'
    color = 'white'
elif charater_1['name'] == 'hayato':
    ability = 'give damage'
    color = 'blue'
else:
    ability = 'comuflague'
    color = 'black'

charater_1['ability'] = ability
charater_1['color'] = color
print('\nchanged character!')
print(f"\n{charater_1}")

''' Removing key values pair '''

alein_1 =  {'color': 'yellow', 'name': 'harry'}
del alein_1['color'] # we already know about the del function to delete the object
print(alein_1)

''' lets create a program where class 8 students data stored and we write some sntences '''
''' we will print their roll no '''

student_roll = {
    'Lucky': 1,
    'sahil': 2,
    'aniket': 3
}
roll = student_roll['aniket'] # here we stored key value of student_roll's item
print(f"Roll no of aniket is {roll}") # here we print it

''' use of get() method '''

alein_1 = {'name': 'ricco', 'age': 34}
point_value = alein_1.get('point', 20) # it is mainly use for destroying the errors like keyerror
print(point_value)

''' loop in dictionary '''

persons = {
    'sahil': 'python',
    'vivek': 'java',
    'aditya': 'c++',
    'lucky': 'python'
}
print("\nLooping in dictionary")
for key, value in persons.items(): # now here we created two variables key and value theat stores dictionary's key = value.
    print(f"{key}: {value}")
    print(f"{key}'s favourite language is {value}.")

# /////////////////////

pers = {
    'sahil': 'python',
    'vivek': 'java',
    'aditya': 'c++'
}
print("\nworking with keys")
for name in pers.keys(): #  keys() method is used for when we don't need to work with all the values od dictionary
    print(f"{name.title()}")

#////////////////////////

friend = {
    'sahil': 'python', # ''' here we code this whole programe from this code we can send message to the particular persons from the dictionary '''
    'vivek': 'java',
    'aditya': 'c++',
    'lucky': 'python'
}
print("\nsending message to selected persons")
invite = ['lucky', 'vivek'] # here this is a list where we store the person that we have to send the message
for sd in friend.keys(): # this is a loop that print all the persons name from the dictionary
    print(f"hii {sd}")

    if sd in invite: # here we create a condition that allow python to print message to the persons those who are in the list 
        language = friend[sd].title() # we store the languages of the persons
        print(f"\t hey! {sd.title()} i know you love {language}")

''' loopin through a particular order '''

friend = {
    'sahil': 'python', 
    'vivek': 'java',
    'aditya': 'c++',
    'lucky': 'python'
}
print("\nloopin in order")
for name in sorted(friend):
    print(f"{name}, thank's for comming") # here we code this for printing message to all in a alphabetical arangement order

''' looping through the values '''
# Now here we learn how to work with only values 
# sometime's before we learn work with keys

friend = {
    'sahil': 'python', 
    'vivek': 'java',
    'aditya': 'c++',
    'lucky': 'python'
}
print("\nworking with values")
for language in friend.values():
    print(f"{language}")

friend = {
    'sahil': 'python',          
    'vivek': 'java', 
    'aditya': 'c++',
    'lucky': 'python'
}
print("\nprinting unique language")
for language in set(friend.values()):
    print(f"{language}")

''' list of dictionary '''
alien_0 = { 
    'name':'haryy', 
    'color': 'red' 
    }
alien_1 = { 
    'name': 'john', 
    'color': 'yellow' 
}
alien_2 = { 
    'name': 'hactor', 
    'color': 'black' 
}

charater = [
    alien_0,
    alien_1,
    alien_2
]
print(f"\nList of dictionary")
for alien in charater:
    print(alien) 

# loops of dictionary's list
# now here we are going to write a program that prints 20 character and their properties
print("\nprinting lists of characters")
charaters = [] # here we create a empty list for adding all the dictionary or all characters info

for numbers in range(20): # here we created a loop that runs for 20 times
    add_character = {'name':'adam', 'color': 'red', 'height': 5.9} # now here is the character that is going to the loop
    charaters.append(add_character) # now here we add the character into the list that we created before

for char in charaters[:5]: # here this is a another loop we created it for printing the character for 5 times 
    print(char)

print(".........." )
print(len(charaters)) # this code print total character by counting it 

# now lets do some conditions and loops with dictionary list
print("\nDictionar's work with list loop and condition")

alien = []
for all_aliens in range(30):
    new_alien = {'name': 'henrry', 'roll': 20}
    alien.append(new_alien)
    for alie in alien[:3]:
        if alie['name'] == 'henrry':
            alie['name'] = 'lucky'
for ch in alien[:5]:
    print(ch)
print("........")
print(f"total number of all {len(alien)}")

''' List in a dictionary '''

print(" \nList in dictionary practice 1 ")
cake = {
    'cream_flavour': 'vanila',
    'topping': ['strawberry', 'chocolate'] # we can store list inside the dictionary keys

}

print(f"We are making your {cake['cream_flavour']} cake"
      " with these toppings:")

for toppings in cake['topping']:
    print(toppings)

""" lets do some more works with this """

print("\n2nd project")
students = {
    'shahil': ['math, science, english'],
    'vivek': ['hindi', 'science'],
    'zahir': ['math', 'gk']
}
for name, subject in students.items():
    print(f"{name}'s favourite languages are: ")
    for lang in subject:
        print(lang)

""" dictioanry inside the dictionary """

persons = {
    "person1": {
        'first': 'Sam',
        'last': 'Altman',
        'location': 'New York'

    },
    "person2": {
        'first': 'Sundar',
        'last': 'pichai',
        'location': 'San fransisco'
    }
}

for person,p_info in persons.items():
    print(f"\n{person}")
    full_name = f"Full name: {p_info['first'] + p_info['last']}"
    loc = f"Location: {p_info['location']}"

    print(full_name)
    print(loc)