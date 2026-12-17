# 🧱 Object-Oriented Programming (OOP) in Python

This repository contains practical Python implementations and problem-solving exercises covering **OOP Fundamentals** and the **Four Pillars of Object-Oriented Programming**. Each module includes real-world simulations, magic methods, and structured class designs.

---

## 📂 Repository Structure

| File Name | Topic | Key Concepts & Projects Covered |
| :--- | :--- | :--- |
| **`01_oop_fundamentals.py`** | OOP Fundamentals | Classes, objects, `__init__` constructors, `self`, instance variables, magic/dunder methods (`__str__`, `__add__`, `__sub__`, `__mul__`, `__truediv__`), and object aggregation (`has-a` relationship).<br>**Projects:** `Atm` system, `Fraction` calculator, `Rectangle` geometry, `Bank_Account`, `Flashcard` game, 2D `Point` & `Line` distance calculator, `Card` & `Deck` simulator, and `Location` reflection. |
| **`02_encapsulation.py`** | Pillar 1: Encapsulation | Data hiding using private attributes (`__balance`, `__counter`), getter and setter methods, static methods (`@staticmethod`), and instance tracking.<br>**Projects:** Secure `Atm` with customer ID counter, `Instructor` course eligibility & allocation system, `Student` admission validator, and `Scoop` & `Bowl` ice-cream shop. |
| **`03_inheritance.py`** | Pillar 2: Inheritance | Code reusability (`is-a` relationship), `super()` keyword for accessing parent constructors and methods, Method Resolution Order (MRO), and inheritance types (Single, Multilevel, Hierarchical, Multiple).<br>**Projects:** `Phone`/`SmartPhone` hierarchy, `Vehicle`/`Bus` fare calculator, `Bill` payment modes (`cheque` & `cash`), and custom `FlexibleDict` inheriting from built-in `dict`. |
| **`04_polymorphism.py`** | Pillar 3: Polymorphism | Method overriding across parent-child classes, simulated method overloading using default arguments (`Shape.area`), and operator overloading via magic methods. |
| **`05_abstraction.py`** | Pillar 4: Abstraction | Enforcing design constraints using the `abc` module (`ABC` base class and `@abstractmethod` decorators).<br>**Projects:** `BankApp`/`MobileApp` security enforcement and `Polygon` abstract geometry (`Rectangle` & `Triangle`). |

---

## 🚀 How to Use
1. Clone the repository:
   ```bash
   git clone https://github.com<your-oop-repo-name>.git
   ```
2. Navigate to the folder and run any script using Python:
   ```bash
   python 01_oop_fundamentals.py
   ```

---

## 🛠️ Tools & Language
* **Language:** Python 3
* **Concepts:** Classes & Objects, Magic Methods, Aggregation, Encapsulation, Inheritance, Polymorphism, Abstraction
