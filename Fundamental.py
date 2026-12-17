# ======================================================================
# OOP FUNDAMENTALS: class, object, self, constructor, methods
# ======================================================================

# #The main power of OOP is to create it's own data type
# ## 1. Class is the blue print for the object
# ## 2. Object is the instance of class
# ## 3. self is itself an object
# ## 4. Constructor is to inialize the object as (self)
# ## 5. Inside class every fn made is called method not fn e.g list.append() it's method of list but len() it's function

# ----------------------------------------------------------------------
# Task 1: ATM machine (class, object, constructor, methods)
# ----------------------------------------------------------------------
class Atm:

    def __init__(self):
        self.pin = ''
        self.balance = 0
        self.menu()

    def menu(self):
        user_input = input('''
        1. press 1 to Set Pin
        2. press 2 to Insert Amount
        3. press 3 to Withdraw
        4. press 4 to Update Pin
        5. press 5 to Check Balance
        6. Press Anything To Exit
        ''')

        if user_input == '1':
            self.create_pin()

        if user_input == '2':
            self.insert_amount()

        if user_input == '3':
            self.withdraw()

        if user_input == '4':
            self.update_pin()

        if user_input == '5':
            self.check_balance()

    def create_pin(self):
        user_pin = input('enter the pin: ')
        self.pin = user_pin

        user_bal = int(input('Enter the amount: '))
        self.balance = user_bal

        print('pin created successfully')
        self.menu()

    def insert_amount(self):
        user_input = input('Enter the pin: ')
        if user_input == self.pin:
            user_amount = int(input('Enter the money: '))
            self.balance += user_amount
        else:
            print('Incorrect pin')
            #self.menu()
        self.menu()

    def withdraw(self):
        user_input = input('Enter the pin: ')
        if user_input == self.pin:
            user_amount = int(input('Enter the money: '))
            if user_amount <= self.balance:
                self.balance -= user_amount
            else:
                print('Insufficient Balance')
                #self.menu()
        else:
            print('Incorrect pin')
            #self.menu()
        self.menu()

    def update_pin(self):
        old_pin = input('Enter the pin: ')
        if old_pin == self.pin:
            new_pin = input('enter new pin: ')
            self.pin = new_pin
        else:
            print('Incorrect pin ')
            #self.menu()
        self.menu()

    def check_balance(self):
        user_input = input('Enter the pin: ')
        if user_input == self.pin:
            print('your amount is ', self.balance)
        else:
            print('Incorrect pin')
            #self.menu()
        self.menu()

atm1 = Atm()

# ----------------------------------------------------------------------
# Task 2: Rectangle: perimeter, area, display
# ----------------------------------------------------------------------
# ##Write a Rectangle class in Python language, allowing you to build a rectangle with length and width attributes.
#
# ##Create a Perimeter() method to calculate the perimeter of the rectangle and a Area() method to calculate the area of ​​the rectangle.
#
# ##Create a method display() that display the length, width, perimeter and area of an object created using an instantiation on rectangle class.

class Rectangle :

    def __init__(self,length,width):
        self.length = length
        self.width = width

    def perimeter(self):
        perimeter_value = 2 * (self.length + self.width)

        return perimeter_value

    def area(self):
        area = self.length * self.width

        return area

    def display(self):
        print('the length of rectangle',self.length)
        print('the width of rectangle',self.width)
        print('the perimeter of rectangle', self.perimeter())
        print('the area of rectangle', self.area())

rect1  = Rectangle(3,4)

rect1.display()

print(rect1.perimeter(),rect1.area())

# ----------------------------------------------------------------------
# Task 3: BankAccount (deposit / withdrawal / bank fees / display) - with input()
# ----------------------------------------------------------------------
# Create a Python class called BankAccount which represents a bank account, having as attributes: accountNumber (numeric type), name (name of the account owner as string type), balance.
#
# Create a constructor with parameters: accountNumber, name, balance.
#
# Create a Deposit() method which manages the deposit actions.
#
# Create a Withdrawal() method which manages withdrawals actions.
#
# Create an bankFees() method to apply the bank fees with a percentage of 5% of the balance account.
#
# Create a display() method to display account details.
#
# Give the complete code for the BankAccount class.

#YEAH CODE HAY WITH INPUT IS K NECHY LIKH RHA HU WITHOUT INPUT

class BankAccount():

    def __init__(self,name,account_number,balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance
       # self.bank_fees()

    def deposit(self):
        user_amount = int(input('Enter the amount: '))
        self.balance += user_amount

        print('successfully deposited ',user_amount)
        print('your balance, ',self.balance)

    def withdrawal(self):
        user_amount  = int(input('Enter the amount: '))
        if user_amount <= self.balance:
            self.balance -= user_amount
            print('successfully withdrawal ',user_amount)
            print('your balance, ',self.balance)

        else:
            print('Insufficent Balance')

    def bank_fees(self):
        bank_fee = self.balance * 0.05
        self.balance = self.balance - bank_fee

    def display(self):
        print('account name is: ',self.name)
        print('account num is: ',self.account_number)
        print('your balance is: ',self.balance)

new_account = BankAccount('musab',90078601,5000)

new_account.withdrawal()
new_account.deposit()
new_account.display()

# ----------------------------------------------------------------------
# Task 4: BankAccount - same task, amounts passed as arguments (no input)
# ----------------------------------------------------------------------
class BankAccount():

    def __init__(self,name,account_number,balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance
       # self.bank_fees()

    def deposit(self,amount):
        self.balance += amount

        print('successfully deposited ',amount)
        print('your balance, ',self.balance)

    def withdrawal(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print('successfully withdrawal ',amount)
            print('your balance, ',self.balance)

        else:
            print('Insufficent Balance')

    def bank_fees(self):
        bank_fee = self.balance * 0.05
        self.balance = self.balance - bank_fee

    def display(self):
        print('account name is: ',self.name)
        print('account num is: ',self.account_number)
        print('your balance is: ',self.balance)

new_account = BankAccount('musab',90078601,5000)

new_account.withdrawal(700)
new_account.deposit(1000)
new_account.display()

# ----------------------------------------------------------------------
# Task 5: FlashCard (random fruit colour quiz)
# ----------------------------------------------------------------------
# Build a flashcard using class in python. A flashcard is a card having information on both sides, which can be used as an aid in memoization. Flashcards usually have a question on one side and an answer on the other.
#
# Example 1:
#
# Approach:
#
# Create a class named FlashCard.
# Initialize dictionary fruits using init() method. Here you have to define fruit name as key and it's color as value. E.g., {"Banana": "yellow", "Strawberries": "pink"}
# Now randomly choose a pair from fruits by using random module and store the key in variable fruit and value in variable color.
# Now prompt the user to answer the color of the randomly chosen fruit.
# If correct print correct else print wrong.

import random
class FlashCard():

    def __init__(self):
        self.fruit_colors = {
    "Banana": "yellow",
    "Strawberries": "pink"
    }

    def play(self):
       while True:
            fruit_names = list(self.fruit_colors.keys())
            fruit = random.choice(fruit_names)
            color = self.fruit_colors[fruit]

            user_answer = input(f'what is the color of,{fruit}: ')

            if user_answer.lower() == color.lower():
                print('correct')

            else:
                print('wrong')
            play_again = input('Enter 0 if you want to play play_again: ')

            if play_again != '0':
                break

flash_card = FlashCard()

flash_card.play()

# ----------------------------------------------------------------------
# Task 6: 2D Point and Line (distance, origin distance, point on line)
# ----------------------------------------------------------------------
# Write OOP classes to handle the following scenarios:
#
# A user can create and view 2D coordinates
#
# A user can find out the distance between 2 coordinates
#
# A user can find find the distance of a coordinate from
# origin
#
# A user can check if a point lies on a given line
#
# A user can find the distance between a given 2D point and a given line

class Point:

    def __init__(self,x,y):
        self.x_cord = x
        self.y_cord = y

    def __str__(self):
        return f'({self.x_cord},{self.y_cord})'

    def euclidean_distance(self,other):
        d = ((self.x_cord - other.x_cord)**2 + (self.y_cord - other.y_cord)**2)**0.5
        return d

    def distance_from_origin(self):
       # return self.euclidean_distance(Point(0,0))
       return (self.x_cord**2+self.y_cord**2)**0.5

class Line:

    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

    def __str__(self):
        return f'{self.a}x + {self.b}y + {self.c} = 0'

    def point_on_line(self,point):

        if self.a*point.x_cord + self.b*point.y_cord + self.c == 0:
            return 'Lies on the line'

        else:
            return 'point not lie on line'


    def shortest_distance(self,point):
        return abs(self.a*point.x_cord + self.b*point.y_cord + self.c) / (self.a**2+self.b**2)**0.5

p1 = Point(-4,1)
p2 = Point(4,5)
print(p1)
print(p2)
print(Point.euclidean_distance(p1,p2))
print(p1.euclidean_distance(p2))
print(p1.distance_from_origin())
line1 = Line(1,2,2)
print(line1)
print(line1.point_on_line(p1))
print(line1.shortest_distance(p2))

# ----------------------------------------------------------------------
# Task 7: Object as function argument (outside the class vs inside)
# ----------------------------------------------------------------------
#yeah sb bs is liye hay k method ek bhar bh bna kr object k atributes ko use kia ja skta hay
#Lekin yeah hay k hum method hamesha andr hi bnaye gay yeahi best practice hay

class Person:

  def __init__(self,name,gender):
    self.name = name
    self.gender = gender

# outside the class -> function
def greet(person):
  print(id(person))
  person.name = 'ankit' # ab yha name  = person yeh normal fn ka kaam hay but nechy wali line daikho
  print(person.name) # hum nae class k atribute ko uthaya name k or marameter k bina nh ho skta tha

p = Person('nitish','male')
print(id(p)) #yha pr p ek cheez hay us k andr ke class mae pary 2no atribute ka data nh daikhna 1 cheez smjho
greet(p)
print(p.name)

# ##What is Instance variable, instnce variable ame har object k hisab sai alg value store hogi e.g
#
# class person:
#
#     def __init__(self,name,gender):
#         self.name = name
#         self.gender = gender
#
#     def display():
#         return self.name , self.gender
#
# ab yha 2 alag object bnay gay or **name** variable ek hi hay but 2 alag value hold kry ga

# ----------------------------------------------------------------------
# Task 8: Count instances of a class (class variable)
# ----------------------------------------------------------------------
# ###`Q1:`Count number of instances of a class created in Python?
#
# Example:
# Say `Car` is any class.
# ```
# maruti = Car()
# bmw = Car()
# honda = Car()
# ```
# So after creating above instances. We want to count how many instances are created of Car class.
#
# For above example `no of instances = 3`.
#
# Write a program for above problem.

class Car:
    instance_count = 0

    def __init__(self):
        Car.instance_count += 1
        self.__instance_number = Car.instance_count

    def get_instance_number(self):
        return self.__instance_number

xli = Car()

gli = Car()

yaris = Car()

print(Car.instance_count)

# ----------------------------------------------------------------------
# Task 9: Deck of cards (Deck uses Card objects inside)
# ----------------------------------------------------------------------
# ###`Q-2:` Create a deck of cards class. Internally, the deck of cards should use another class, a card class. Your requirements are:
#
# * The `Deck` class should have a deal method to deal a single card from the deck
# * After a card is dealt, it is removed from the deck.
# * There should be a shuffle method which makes sure the deck of cards has all 52 cards and then rearranges them randomly.
# * The Card class should have a suit (Hearts, Diamonds, Clubs, Spades) and a value (A,2,3,4,5,6,7,8,9,10,J,Q,K)
#
# `Deck` Class
# * It is class of all possible cards in a deck. Total 52 cards.
# * Methods - `deal()` it will take out one card from the deck of cards.
# * Deck of cards should get shuffeled while creating the deck object.
# * `no of cards remaining in deck - <number>` should dsiplay on printing any deck object.
#
# `Card` class
# * It is a class of card
# * Atrributes - `suit` and `value`
# * `<suit> of <value>` should dsiplay on printing any card object.

import random

class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def __str__(self):
        return f'({self.value}) of ({self.suit})'

class Deck:

    def __init__(self):
        #self.cards = [] # is ko repeat mae bnaya hay ajeeb baat yeah hay 1st waly ko repeat kh rha hu na bh bnau to koi msla nh
        self.shuffle()

    def shuffle(self):
        self.suits = ['Heart','Spade','Club','Diamond']
        self.values = ['A','1','2','3','4','5','6','7','8','9','J','Q','K']

        self.cards = []
        for suit in self.suits:
            for value in self.values:
                self.cards.append(Card(suit,value))
        random.shuffle(self.cards)

    def deal(self):
        if len(self.cards) == 0:
            return 'Deck is empty'
        else:
            return self.cards.pop()

deck = Deck()

print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())
print(deck.deal())