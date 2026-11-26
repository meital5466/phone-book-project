# Phone Book App 📒

A command-line phone book application built in Python as the final project of the OOP module at Success College.

## Features
- Add regular and business contacts
- Remove, update and search contacts by name
- Display all contacts
- Show total number of contacts

## OOP Concepts Used
| Concept | Where |
|---|---|
| Classes & Objects | `Contact` |
| Inheritance | `BusinessContact` inherits from `Contact` |
| Polymorphism | Each contact type prints itself differently via `__str__` |
| Encapsulation | Private contacts list (`__contacts`) in `PhoneBook` |
| Interface & Abstraction | `Searchable` abstract class |
| Dunder Methods | `__init__`, `__str__`, `__len__` |
| Operator Overloading | `phone_book += contact` via `__add__` |

## How to Run
```
python main.py
```
