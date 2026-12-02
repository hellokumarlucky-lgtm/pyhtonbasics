# DEFINATION

# what does if statement do ?
# if statement is use for applying conditions in python for example if a man whose age is less than 15 so he can't enter this website
age = 13
if age > 15: # it create a condition if the 13 is greter than 15 then it true and print anything
    print("you can come")
else: # it's conditions says that if the condition is not true then print anything
    print("you can't")

# IF STATEMENT WITH LIST 
cars = ['Tata','bmw','suzuki','citron'] # here we know how we can modify any specific elements from the list 
for car in cars:
    if car == 'bmw': # by using if Statements 
        print(car.upper())
    else:
        print(car.lower())

# SIMPLE IF ////////
score = 20
if score > 14:
    print("You made a high score")

# IF - ELSE CHAIN //////////
# it create a condition when the statement is false 
# for example 
score = 20 
if score > 14:
    print("You Made a high score")
else: # Here you can see the second condition if the statement is false so it print this below
    print("You just break the score")

# IF - Elif - Else CHAIN /////////
# in this section we can create multiple conditions 
# for example 
score = 250
if score == 250:
    print("You won!")
elif score > 300:
    print("You made a high score")
else:
    print("you loose!") # Here we create multiple condition if first one is not true so the python check for second one if it is also not true then it print (You loose!)

# Lets do list work using if statement

# here we create this 
topping = ['mushroom','carrot','onion','fries'] # thik this line of code like a man adding these topping to his pizza
for request in topping:
    print(f"\nAdding {request}")# think this code like the owner accept man's topping

print("\nthanks for coming")# we created here a program that display every items from the list within a sentence

# 2nd work
# Imagine what if the man ask for chicken and their is no chicken so
# now here we will use if conditional statement
# lets check
topping = ['mushroom','carrot','onion','fries','chicken'] # here the man request for this topping
for request in topping:
    if request == 'chicken': # but in the resturant there isno chicken 
        print(f"\nsorry we have no chicken") # so here the owner say wehav eno chicken
    else: # here owner adding all item except chicken
        print(f" \nadding.. {request} to your pizza")

# 3rd work
topping = [] # here a man come to the resturant and he did not request for any toppings it means a empty list
if topping: # so here we create a condition if any item in list available
    for request in topping: # so continue the loop
        print(f"Adding {request}") # like adding _______
else: # otherwise ask this 
    print("\ndo you want a plain pizza..?")

# 4th work
# now here the owner have a stock 
available = ['mushroom','chicken','peperonie','pepricon'
             'corn','cheese','butter']
topping = ['mushroom', 'fish','soya souse','pepricon']

for topping in available:
    if topping == available:
        print
