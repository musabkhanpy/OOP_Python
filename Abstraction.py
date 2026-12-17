# ======================================================================
# ABSTRACTION: abstract classes and abstract methods
# ======================================================================

# #ABSTRACTION
#
# basically parent class ek constraint pass krta hay k jab tk koi method jis ko abstract k andr likha gya hay woh child class mae nh hoga tb tk child parent ko inherit nh kr skta
#
# 2bd point k abstract methd mae koi certain amount of logic nh hota just ek constraint hota hay k xyz method jo parent mae hay woh bnao tb hi srf parent ko inherit kr pao gay warna nh

# ----------------------------------------------------------------------
# Task 1: BankApp (abstract) and MobileApp
# ----------------------------------------------------------------------
from abc import ABC,abstractmethod

class BankApp(ABC):

    def data_base(self):
        print('connected to data base')

    @abstractmethod
    def security(self):
        pass

class MobileApp(BankApp):

    def mobile_login(self):
        print('login in to mobile')

    def security(self): #agr mae security ka method nh bnau ga to parent ko inherit nh kr skta
        print('mobile security')

mobile_app = MobileApp()
mobile_app.mobile_login()

# ----------------------------------------------------------------------
# Task 2: Polygon (abstract) -> Rectangle and Triangle (area)
# ----------------------------------------------------------------------
# Write a program that has an abstract class Polygon. Derive two classes Rectangle and Triamgle from Polygon and write methods to get the details of their dimensions and hence calculate the area.

from abc import ABC, abstractmethod


class Polygon(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Polygon):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Triangle(Polygon):

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return (self.base * self.height) * 0.5

rectangle = Rectangle(10, 5)
triangle = Triangle(10, 6)

print(rectangle.area())
print(triangle.area())