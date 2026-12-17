# ======================================================================
# ENCAPSULATION: private data (__), getters / setters
# ======================================================================

# ----------------------------------------------------------------------
# Task 1: ATM with private balance and private class-level counter
# ----------------------------------------------------------------------
class Atm:

    __counter = 0

    def __init__(self):
        self.pin = ''
        self.__balance = 0
        Atm.__counter += 1
        self.atm_id = Atm.__counter
        #self.menu()

    @staticmethod
    def get_counter():
        return Atm.__counter

    def get_balance(self):
        return self.__balance

    def set_balance(self,new_val):
        if type(new_val) == int:
            self.__balance = new_val
        else:
            return 'Enter only int'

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
        #self.menu()

    def insert_amount(self):
        user_input = input('Enter the pin: ')
        if user_input == self.pin:
            user_amount = int(input('Enter the money: '))
            self.__balance += user_amount
        else:
            print('Incorrect pin')
            #self.menu()
        #self.menu()

    def withdraw(self):
        user_input = input('Enter the pin: ')
        if user_input == self.pin:
            user_amount = int(input('Enter the money: '))
            if user_amount <= self.__balance:
                self.__balance -= user_amount
            else:
                print('Insufficient Balance')
                #self.menu()
        else:
            print('Incorrect pin')
            #self.menu()
        #self.menu()

    def update_pin(self):
        old_pin = input('Enter the pin: ')
        if old_pin == self.pin:
            new_pin = input('enter new pin: ')
         #   self.pin = new_pin
        else:
            print('Incorrect pin ')
            #self.menu()
        #self.menu()

    def check_balance(self):
        user_input = input('Enter the pin: ')
        if user_input == self.pin:
            print('your amount is ', self.__balance)
        else:
            print('Incorrect pin')
            #self.menu()
        #self.menu()

atm1 = Atm()

atm2 = Atm()

atm3 = Atm()

print(atm3.atm_id)

print(Atm.get_counter())

# ----------------------------------------------------------------------
# Task 2: Instructor: eligibility and course allocation (all private)
# ----------------------------------------------------------------------
# ##  Problem  based on OOP Python.
#
# TechWorld, a technology training center, wants to allocate courses for instructors. An instructor is identified by name, technology skills, experience and average feedback. An instructor is allocated a course, if he/she satisfies the below two conditions:
# - eligibility criteria:
#     - if experience is more than 3 years, average feedback should be 4.5 or more
#     - if experience is 3 years or less, average feedback should be 4 or more
# - he/she should posses the technology skill for the course
#
# Identify the class name and attributes to represent instructors. Write a Python program to implement the class chosen with its attributes and methods.
#
# **Note:**
# - Consider all instance variables to be private and methods to be public.
# - An instructor may have multiple technology skills, so consider instance variable, technology_skill to be a list.
# - *check_eligibility()*: Return true if eligibility criteria is satisfied by the instructor. Else, return false
# - *allocate_course(technology)*: Return true if the course which requires the given technology can be allocated to the instructor. Else, return false.
#
# Represent a few objects of the class, initialize instance variables using setter methods, invoke
# appropriate methods and test your program.

class Instructor:

    def __init__(self):
        self.__name = ''
        self.__tech_skills = []
        self.__experience = 0
        self.__avg_feedback = 0

    def set_name(self,name):
        self.__name = name

    def set_tech_skills(self,tech_skill):
        self.__tech_skills = tech_skill

    def set_experience(self,experience):
        self.__experience = experience

    def set_avg_feedback(self,avg_feedback):
        self.__avg_feedback = avg_feedback



    def check_eligibility(self):
        if self.__experience > 3 and self.__avg_feedback >= 4.5 :
            return True
        elif self.__experience <= 3 and self.__avg_feedback >= 4 :
            return True
        else :
            return False

    def allocate_course(self,technology):
        if self.__experience and technology in self.__tech_skills :
            return True
        else:
            return False

instructor1 = Instructor()
instructor1.set_name('musab')
instructor1.set_experience(3.5)
instructor1.set_tech_skills(['python','Sql','Numpy'])
instructor1.set_avg_feedback(4)

print(instructor1.check_eligibility())
print(instructor1.allocate_course('python'))

# ----------------------------------------------------------------------
# Task 3: Rectangle area and is_square (private length / height)
# ----------------------------------------------------------------------
# ### `Q-3`: Find the area of a rectangle.
#
# Approach:
# - The class name should be _Rectangle_.
# - The constructor should accept two parameters *length* and *height* but you can't pass the values directly to it while creating the constructor. E.g., rectangle = Rectangle(length=10, height=8) <-- you can't do that while creating the instances.
# - Create a method called *area()* which has no parameters.
# - Create a method called *is_square()* which also has no parameters. Return True if the rectangle is a square otherwise return False.
# - If you are using a if-else block inside the *is_square()* method, then use the one-linear syntax.

class Rectangle:

    def __init__(self):
        self.__length = 0
        self.__height = 0

    def set_length(self,length):
        self.__length = length

    def set_height(self,height):
        self.__height = height

    def area(self):
        return self.__length*self.__height

    def is_square(self):
        return True if self.__length == self.__height else False

rect = Rectangle()

rect.set_height(4)
rect.set_length(10)
print(rect.area())
print(rect.is_square())

# ----------------------------------------------------------------------
# Task 4: Student admission (valid age / marks, qualified)
# ----------------------------------------------------------------------
# ### `Q-5:` Problem 5
#
# **Statement:** A university wants to automate their admission process. Students are admitted based on the marks scored in the qualifying exam. A student is identified by student id, age and marks in qualifying exam. Data are valid, if:
# - Age is greater than 20
# - Marks is between 0 and 100 (both inclusive)
#
# A student qualifies for admission, if
# - Age and marks are valid and
# - Marks is 65 or more
#
# Write a python program to represent the students seeking admission in the university. The details of student class are given below.
#
# (is task ke sath notebook mein class diagram ki image thi)

class Student:

    def __init__(self):
        self.__student_id = None
        self.__marks = None
        self.__age = None

    def set_student_id(self,student_id):
        self.__student_id = student_id

    def set_marks(self,marks):
        self.__marks = marks

    def set_age(self,age):
        self.__age = age

    def get_student_id(self):
        return self.__student_id

    def get_marks(self):
        return self.__marks

    def get_age(self):
        return self.__age

    def is_valid(self):
        return True if self.__age > 20 and 0 <= self.__marks <= 100 else False

    def is_qualified(self):
        return True if self.is_valid() is True and self.__marks >= 65 else False

student1 = Student()

student1.set_age(21)
student1.set_marks(67)
student1.set_student_id(1)
print(student1.is_valid())
print(student1.is_qualified())

# ----------------------------------------------------------------------
# Task 5: Ice-cream Scoop and Bowl (basic)
# ----------------------------------------------------------------------
# ###`Q-6:` Ice-Cream Scoops and Bowl shop
#
# 1. Create a class `Scoop` which has one public property `flavor` and one private proptery `price`. Take `flavor` values during object creation.
# 2. Create a class `Bowl` with private prperty `scoop_list` which will have list of scoopd object.
# 3. Create a method `add_scoops` in `Bowl` class which will add any no of `Scoop` objects given as parameter and store it in `scoops_list`.
# 4. Make getter and setter method for `price` property.
# 5. Make a method `display` to display `flavour` and `price` of each `Scoop` in `scoop_list` and print total price of the bowl by adding all flavour scoops prices.
#
# 6. Make a method `sold` in both `Scoop` class and `Bowl` class to print no of quantity sold.
#
#
#
# Making advancement in the above classes. `Scoop` and `Bowl`
# 1. Introduce a property `max_scoops` in `Bowl` class to signify maximum scoops that a bowl can have, exceeding that it will display `Bowl is full`. Take default value as `3`.
#
# 2. `no_of_scoop` in `Scoop` class with default value of `1`
#
# 3. Print `<flavour> added` with every scoop added.

class Scoop:

    tot_sold = 0

    def __init__(self, flavour):
        self.flavour =  flavour
        self.__price = 0

        Scoop.tot_sold += 1
        self.sold_count = Scoop.tot_sold # yha instance variuable ka name sold nh rkh parha bcz contradiction arah tha

    def set_price(self,price):
        self.__price = price

    def get_price(self):
        return self.__price

    def sold(self):

        print('total scoop sold',self.sold_count)


class Bowl:

    tot_sold = 0

    def __init__(self):
        self.__scoop_list = []

        Bowl.tot_sold += 1
        self.sold_count = Bowl.tot_sold

    def add_scoop(self,*scoops):
        for scoop in scoops:
            self.__scoop_list.append(scoop)

    def display(self):
        total_price = 0
        for scoop in self.__scoop_list:
            print(scoop.flavour,'-',scoop.get_price())
            total_price += scoop.get_price()
        print(total_price)

    def sold(self):

        print('total bowl sold',self.sold_count)

s1 = Scoop('chocolate')
s1.set_price(100)
s2 = Scoop('vanilla')
s2.set_price(50)
s3 = Scoop('mango')
s3.set_price(50)
bowl = Bowl()

bowl.add_scoop(s1,s2,s3)
bowl.display()
bowl.sold()
s3.sold()

# ----------------------------------------------------------------------
# Task 6: Ice-cream Scoop and Bowl (advanced: max_scoops, no_scoop)
# ----------------------------------------------------------------------
class Scoop:

    tot_sold = 0

    def __init__(self, flavour,no_scoop = 1):
        self.no_scoop = no_scoop
        self.flavour =  flavour
        self.__price = 0

        Scoop.tot_sold += 1
        self.sold_count = Scoop.tot_sold # yha instance variuable ka name sold nh rkh parha bcz contradiction arah tha

    def set_price(self,price):
        self.__price = price

    def get_price(self):
        return self.__price

    def sold(self):

        print('total scoop sold',self.sold_count)


class Bowl:

    tot_sold = 0


    def __init__(self,max_scoops=3):
        self.__scoop_list = []
        self.max_scoops = max_scoops

        Bowl.tot_sold += 1
        self.sold_count = Bowl.tot_sold



    def add_scoop(self,*scoops):
        if len(scoops) + len(self.__scoop_list) <= self.max_scoops:
            for scoop in scoops:
                self.__scoop_list.append(scoop)
                print(scoop.flavour,'added')
        else:
            print('max scoop limit is 3')


    def display(self):
        total_price = 0
        for scoop in self.__scoop_list:
            print(scoop.flavour,'-',scoop.get_price())
            total_price += scoop.get_price()
        print(total_price)

    def sold(self):

        print('total bowl sold',self.sold_count)

s1 = Scoop('chocolate')
s1.set_price(100)
s2 = Scoop('vanilla')
s2.set_price(50)
s3 = Scoop('mango')
s3.set_price(50)
s4 = Scoop('chocolate')
s4.set_price(100)
bowl1 = Bowl()

bowl1.add_scoop(s1,s2,s3)
#bowl1.add_scoop(s4)
bowl1.display()
bowl1.sold()

bowl2 =Bowl()
bowl2.add_scoop(s4)
bowl2.display()
bowl2.sold()