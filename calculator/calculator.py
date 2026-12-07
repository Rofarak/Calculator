from os import read
from tkinter import SE
def add():
    None
def substract():
    None
def multiply():
    None
def divid(first_num):
    None

print(f"{'-' * 10} Калькулятор {'-' * 10}")
print("'0' - чтобы выйти"
      "\n'1' - сложение"
      "\n'2' - вычетание"
      "\n'3' - умножение"
      "\n'4' - деление")

while True:
    choice = int(input())

    if choice == 0:
        break
    elif choice == 1:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"Результат: ", add(first_num, second_num))

    elif choice == 2:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"Результат: ", substract(first_num, second_num))

    elif choice == 3:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"Результат: ", multiply(first_num, second_num))

    elif choice == 4:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"Результат: ", divid(first_num, second_num))

