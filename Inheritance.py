# ======================================================================
# INHERITANCE (is-a)  +  AGGREGATION (has-a)
# ======================================================================


# ======================================================================
# AGGREGATION (has-a)
# ======================================================================

# ##Aggregation
#
# Ek class ke object ke andar doosri class ka object reference ke taur par rakha ho, aur woh doosra object bahar independently exist kar sakta ho → aggregation.
#
# aggregation mae private atribute ko fetch nh kr skty agr dsri class mae private attribvute ho to hm usay use nh kr skty
#
# humy pata kaisay chly ga k aggregation ho rha hay, has a relationship dhundo
#
# 3 atreqay hay yeah krnny k
#
# 1. **agr ek class mae dusri class ka object arha ho to aggregation**
#
# 2. **{has} a  ya {contains} --> (aggregation) / is a (inheritance)
# yeah likha hua hoga**
#
# 3. **sari classes independent rhygi live ek khtm kro dusri khtm nh hogi**

# ----------------------------------------------------------------------
# Task 1: Person has an Address
# ----------------------------------------------------------------------
class Person:

    def __init__(self,name,gender,address):
        self.name = name
        self.gender = gender
        self.address = address

    def print_address(self):
        print(self.address.get_city(),self.address.pin,self.address.state)

    def edit_profile(self,new_name,new_city,new_pin,new_state):
        self.name = new_name
        self.address.edit_address(new_city,new_pin,new_state)

class Address:

    def __init__(self,city,pin,state):
        self.__city = city
        self.pin = pin
        self.state = state

    def get_city(self):
        return self.__city

    def edit_address(self,new_city,new_pin,new_state):
        self.__city = new_city
        self.pin = new_pin
        self.state = new_state

address1 = Address('karachi','75230','Sindh')
person1 = Person('musab','male',address1)
person1.edit_profile('zayan','multan',2130,'punjab')

person1.print_address()

# ----------------------------------------------------------------------
# Task 2: Location has two Points (reflection of destination on x axis)
# ----------------------------------------------------------------------
# Write a program that has a class Point. Define another class Location which has two objects (Location & Destination) of class Point. Also define a function in Location that prints the reflection of Destination on the x axis.

#has a pont likha hay to location k paas point hay
#location main class hay point aggregation perform kr rh hay location k sth

class Location:

    def __init__(self,location,destination):
        self.location = location # 2 point hay p1 k
        self.destination = destination # 2 point hay p2 k

    def reflection_of_destination(self):
        reflection_of_x = self.destination.x
        reflection_of_y = -self.destination.y

        print(f'original destination {self.destination.x} , {self.destination.y}')
        print(f'Reflection on X axis {reflection_of_x} , {reflection_of_y}')

class Point:

    def __init__(self,x=0,y=0):
        self.x = x
        self.y = y

p1 = Point(2,3)
p2 = Point(3,6)
location1 = Location(p1,p2)
location1.reflection_of_destination()


# ======================================================================
# INHERITANCE (is-a)
# ======================================================================

# ##Inheritance

# ----------------------------------------------------------------------
# Task 3: Child gets parent attributes and methods (User -> Student)
# ----------------------------------------------------------------------
class User:

    def __init__(self):
        self.name = 'musab'

    def login(self):
        print('login')

class Student(User):

    def register(self):
        print('registerd')

student = Student()
print(student.name)

# child k paas apna **constructor** hoga to parent kay **constructor** k atribute nh utha skta bina **SUPER** key word k

# ----------------------------------------------------------------------
# Task 4: Child with its own constructor (parent attributes are not set)
# ----------------------------------------------------------------------
class Phone:

    def __init__(self,price,brand,camera):
        print('inside phone class')
        self.price = price
        self.brand = brand
        self.camera = camera

class SmartPhone(Phone):

    def __init__(self,os,ram):
        print('inside the smartphone')
        self.os = os
        self.ram = ram
smartphone = SmartPhone('Ios',4)

# ----------------------------------------------------------------------
# Task 5: Child cannot access parent private members directly
# ----------------------------------------------------------------------
# child can't access private members of the class

class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    #getter
    def show(self):
        print (self.__price)

class SmartPhone(Phone):
    def check(self):
        print(self.__price)

smartphone=SmartPhone(20000, "Apple", 13)
smartphone.show()

# ----------------------------------------------------------------------
# Task 6: Parent private variable used through getter
# ----------------------------------------------------------------------
class Parent:

    def __init__(self,num):
        self.__num=num

    def get_num(self):
        return self.__num

class Child(Parent):

    def show(self):
        print("This is in child class")

child=Child(100)
print(child.get_num())
child.show()

# ----------------------------------------------------------------------
# Task 7: Child constructor without super() (parent __init__ not called)
# ----------------------------------------------------------------------
class Parent:

    def __init__(self,num):
        self.__num=num

    def get_num(self):
        return self.__num

class Child(Parent):

    def __init__(self,val,num):
        self.__val=val

    def get_val(self):
        return self.__val

child=Child(100,10)
try:
    print("Parent: Num:",child.get_num())
except AttributeError as error:
    print("ERROR (expected):", error)  # parent __init__ call hi nahi hua
print("Child: Val:",child.get_val())

# ----------------------------------------------------------------------
# Task 8: Child uses parent variable through inherited method
# ----------------------------------------------------------------------
class A:
    def __init__(self):
        self.var1=100

    def display1(self,var1):
        print("class A :", self.var1)
class B(A):

    def display2(self,var1):
        print("class B :", self.var1)

obj=B()
obj.display1(200)

# ----------------------------------------------------------------------
# Task 9: Method overriding
# ----------------------------------------------------------------------
# Method Overriding
class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class SmartPhone(Phone):
    def buy(self):
        print ("Buying a smartphone")

smartphone=SmartPhone(20000, "Apple", 13)

smartphone.buy()

# #SUPER KEYWORD FN
#
# ##SUPER CAN'T WRITE OUTSIDE THE CLASS
#
# ## SUPER CANNOT USE THE PARENT ATRIBUTES
#
# ## SUPER CAN ACCESS PARENT'S METHOD (INCLUDE CONSTRUCTOR)

# ----------------------------------------------------------------------
# Task 10: super() calls the parent method
# ----------------------------------------------------------------------
class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class SmartPhone(Phone):
    def buy(self):
        print ("Buying a smartphone")
        # syntax to call parent ka buy method
        super().buy()

smartphone=SmartPhone(20000, "Apple", 13)

smartphone.buy()

# super sai parent ka constructor call krwa lia

# ----------------------------------------------------------------------
# Task 11: super().__init__() calls the parent constructor
# ----------------------------------------------------------------------
class Phone :

    def  __init__(self,brand,price,camera):
        print('inside the phone class')
        self.brand = brand
        self.price = price
        self.camera = camera

class SmartPhone(Phone):

    def __init__(self,os,ram,brand,price,camera):
        print('inside smartphone')
        self.os = os
        self.ram = ram
        super().__init__(brand,price,camera)
        print('inside smartphone')

smartphone = SmartPhone('IOS',4,'apple',75000,12)
print(smartphone.ram)

# Inheritance in summary
# A class can inherit from another class.
#
# Inheritance improves code reuse
#
# Constructor, attributes, methods get inherited to the child class
#
# The parent has no access to the child class
#
# Private properties of parent are not accessible directly in child class
#
# Child class can override the attributes or methods. This is called method overriding
#
# super() is an inbuilt function which is used to invoke the parent class methods and constructor

# ----------------------------------------------------------------------
# Task 12: Parent and Child with super().__init__(num)
# ----------------------------------------------------------------------
class Parent:

    def __init__(self,num):
      self.__num=num

    def get_num(self):
      return self.__num

class Child(Parent):

    def __init__(self,num,val):
      super().__init__(num)
      self.__val=val

    def get_val(self):
      return self.__val

child=Child(100,200)
print(child.get_num())
print(child.get_val())

# Types of Inheritance
#
# Single Inheritance
#
# Multilevel Inheritance
#
# Hierarchical Inheritance
#
# Multiple Inheritance(Diamond Problem)
#
# Hybrid Inheritance

# ----------------------------------------------------------------------
# Task 13: Single inheritance
# ----------------------------------------------------------------------
# single inheritance
class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class SmartPhone(Phone):
    pass

SmartPhone(1000,"Apple","13px").buy()

# ----------------------------------------------------------------------
# Task 14: Multilevel inheritance
# ----------------------------------------------------------------------
# multilevel
class Product:
    def review(self):
        print ("Product customer review")

class Phone(Product):
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class SmartPhone(Phone):
    pass

smartphone=SmartPhone(20000, "Apple", 12)

smartphone.buy()
smartphone.review()

# ----------------------------------------------------------------------
# Task 15: Hierarchical inheritance
# ----------------------------------------------------------------------
# Hierarchical
class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class SmartPhone(Phone):
    pass

class FeaturePhone(Phone):
    pass

SmartPhone(1000,"Apple","13px").buy()
FeaturePhone(10,"Lava","1px").buy()

# ----------------------------------------------------------------------
# Task 16: Multiple inheritance
# ----------------------------------------------------------------------
# Multiple
class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class Product:
    def review(self):
        print ("Customer review")

class SmartPhone(Phone, Product): # HIGHER PRECIDENCE LEFT WALY KO MILY GI
    pass

smartphone=SmartPhone(20000, "Apple", 12)

smartphone.buy()
smartphone.review()

# ----------------------------------------------------------------------
# Task 17: Multiple inheritance: Method Resolution Order (MRO)
# ----------------------------------------------------------------------
class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class Product:
    def buy(self):
        print ("Product buy method")

# Method resolution order
class SmartPhone(Phone,Product):
    pass

smartphone=SmartPhone(20000, "Apple", 12)

smartphone.buy()

# ----------------------------------------------------------------------
# Task 18: Output puzzle: method overriding across A -> B -> C
# ----------------------------------------------------------------------
class A:

    def m1(self):
        return 20

class B(A):

    def m1(self):
        return 30

    def m2(self):
        return 40

class C(B):

    def m2(self):
        return 20
obj1=A()
obj2=B()
obj3=C()
print(obj1.m1() + obj3.m1()+ obj3.m2())

# ----------------------------------------------------------------------
# Task 19: Output puzzle: super() and infinite recursion
# ----------------------------------------------------------------------
class A:

    def m1(self):
        return 20

class B(A):

    def m1(self):
        val=super().m1()+30
        return val

class C(B):

    def m1(self):
        val=self.m1()+20 #fn k andr hi fn call ho rha hay to recursion lg gaya and koi end nh to infinite call
        return val
obj=C()
try:
    print(obj.m1())
except RecursionError:
    print("RecursionError: m1() khud ko hi call kar raha hai (infinite recursion)")


# ======================================================================
# PROBLEMS
# ======================================================================

# ----------------------------------------------------------------------
# Task 20: Bill paid by Cheque or Cash (inheritance)
# ----------------------------------------------------------------------
# Write a program with class Bill. The users have the option to pay the bill either by cheque or by cash. Use the inheritance to model this situation

class Bill:

    def __init__(self,pay):
        self.pay = pay
        print('your bill on waiting , please choose one Cheque or Cash')

class Cheque(Bill):
    def bill_pay(self):
        return self.pay
        print('thank you for paying bill by Cheque')

class Cash(Bill):
    def bill_pay(self):
        return self.pay
        print('thank you for paying bill by Cash')

# ----------------------------------------------------------------------
# Task 21: FlexibleDict (subclass of dict, int / str keys work the same)
# ----------------------------------------------------------------------
# As of now we are accessing values from dictionary with exact keys. Now we want to amend accessing values functionality. if a dict have key 1 (int) the even if we try to access values by giving '1' (1 as str) as key, we should get the same result and vice versa.
#
# Write a class FlexibleDict upon builtin dict class with above required functionality.
#
# Hint- dict[key] => dict.__getitem__(key)

class FlexibleDict(dict):

    def __getitem__(self, key):

        if key in self:
            return super().__getitem__(key)

        if isinstance(key, int):
            key = str(key)

        elif isinstance(key, str) and key.isdigit():
            key = int(key)

        return super().__getitem__(key)

flexible_dict = FlexibleDict()

flexible_dict[1] = "Musab"
flexible_dict[2] = "Ali"

print(flexible_dict[1])
print(flexible_dict["1"])

print(flexible_dict[2])
print(flexible_dict["2"])