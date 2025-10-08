from math import *

user_res = input(
    "Здраствуйте!\nЭта программа выводит факториал введеного числа\nВведите число:"
)

while user_res != "Stop":
    if user_res.isdigit():
        user_res = int(user_res)
        print("=" * 30)
        print(f"Факториал {user_res}:", factorial(user_res))
        print("=" * 30)

    user_res = input("Введите число или команду Stop:")

print("=" * 30)
print("Программа завершена")
