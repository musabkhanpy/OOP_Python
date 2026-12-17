# ======================================================================
# POLYMORPHISM: method overriding, method overloading, operator overloading
# ======================================================================

# #Polymorphism
#
# Method Overriding (yeah inheritance mae kr lia hay)
#
# Method Overloading (python mae allow nh hay bcz python nae default parameter dy dia hay)
#
# Operator Overloading (str waly magic method mae daikh lia hay ek operator bht sary kaam kr skta hay)


# ======================================================================
# METHOD OVERRIDING   (basic overriding + super() examples: see 03_inheritance.py)
# ======================================================================

# ----------------------------------------------------------------------
# Task 1: Bus overrides fare() of Vehicle (+10% maintenance)
# ----------------------------------------------------------------------
# Create a Bus child class that inherits from the Vehicle class. The default fare charge of any vehicle is seating capacity * 100. If Vehicle is Bus instance, we need to add an extra 10% on full fare as a maintenance charge. So total fare for bus instance will become the final amount = total fare + 10% of the total fare.
#
# Note: The bus seating capacity is 50. so the final fare amount should be 5500. You need to override the fare() method of a Vehicle class in Bus class.

# Is program sai yeah sekhny ko mila k self just waha lgao jha variable ke value ke need hay

class Vehicle:

    def __init__(self):
        self.__seating_cap = 0

    def get_seat_cap(self):
        return self.__seating_cap

    def set_seat_cap(self,seating_cap):
        self.__seating_cap = seating_cap

    def fare(self):
       return self.__seating_cap * 100

class Bus(Vehicle):

    def fare(self):
        base_fare = super().fare()
        return base_fare + base_fare*0.1

bus = Bus()

bus.set_seat_cap(50)
print(bus.get_seat_cap())
print(bus.fare())

# ----------------------------------------------------------------------
# Task 2: Bus with default seating capacity 50
# ----------------------------------------------------------------------
# Q2
# Create a Bus class that inherits from the Vehicle class. Give the capacity argument of Bus.seating_capacity() a default value of 50.
#
# Use the following code for your parent Vehicle class.

class Vehicle:

    def __init__(self):
        self.__seating_cap = 0

    def get_seat_cap(self):
        return self.__seating_cap

    def set_seat_cap(self,seating_cap = 50):
        self.__seating_cap = seating_cap

    def fare(self):
       return self.__seating_cap * 100

class Bus(Vehicle):

    def seating_capacity(self,seating_cap=50):
        self.set_seat_cap(seating_cap)

    def fare(self):
        base_fare = super().fare()
        return base_fare + base_fare*0.1

bus = Bus()

bus.seating_capacity()
print(bus.fare())


# ======================================================================
# METHOD OVERLOADING (Python mein default parameter se)
# ======================================================================

# ----------------------------------------------------------------------
# Task 3: Shape.area(): circle with 1 argument, rectangle with 2 arguments
# ----------------------------------------------------------------------
# METHOD over loading sasty mae xD
class Shape:

  def area(self,a,b=0):
    if b == 0:
      return 3.14*a*a
    else:
      return a*b

shape = Shape()

print(shape.area(2))
print(shape.area(3,4))


# ======================================================================
# OPERATOR OVERLOADING (magic methods)
# ======================================================================

# ----------------------------------------------------------------------
# Task 4: Fraction: + - * / between two fractions
# ----------------------------------------------------------------------
class Fraction:

    def __init__(self,x,y):
        self.num = x
        self.den = y

    def __str__(self):
        return f'{self.num}/{self.den}'

    def __add__(self,other): #self is one object and other is 2nd object
        new_num = self.num*other.den + other.num*self.den
        new_den = self.den * other.den

        return f'{new_num}/{new_den}'

    def __sub__(self,other):
        new_num = self.num*other.den - other.num*self.den
        new_den = self.den * other.den

        return f'{new_num}/{new_den}'

    def __mul__(self,other):
        new_num = self.num * other.num
        new_den = self.den * other.den

        return f'{new_num}/{new_den}'

    def __truediv__(self,other):
        new_num = self.num * other.den
        new_den = self.den * other.num

        return f'{new_num}/{new_den}'

fr1 = Fraction(2,3)
fr2 = Fraction(3,2)

print(fr1 + fr2)
print(fr1 - fr2)
print(fr1 * fr2)
print(fr1 / fr2)