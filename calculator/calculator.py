from divide.divide import divide
from multiply.multiply import multiply
from add.add import add
from subtract.subtract import subtract


while True:
    print(f"{'-' * 10} Калькулятор {'-' * 10}")
    print("\n'0' - чтобы выйти"
      "\n'1' - сложение"
      "\n'2' - вычетание"
      "\n'3' - умножение"
      "\n'4' - деление")
    choice = int(input())

    if choice == 0:
        break

    elif choice == 1:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"\nРезультат: ", add(first_num, second_num))

    elif choice == 2:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"\nРезультат: ", subtract(first_num, second_num))

    elif choice == 3:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"\nРезультат: ", multiply(first_num, second_num))

    elif choice == 4:
        first_num = float(input("Введите первое число:"))
        second_num = float(input("Введите второе число:"))
        print(f"\nРезультат: ", divide(first_num, second_num))

    wait_for_user = input()
    print('\033[H\033[J', end='', flush=True)
