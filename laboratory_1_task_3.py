user_res = input(
    "Здраствуйте!\nЭта программа определяет четность числа.\nПрограмма завершится, если написать Stop\nВведите целое число:"
)

while user_res != "Stop":
    user_res_int = 0
    if user_res.isdigit():
        user_res_int = int(user_res)
        if user_res_int % 2 == 0:
            print("=" * 30)
            print(f"Число {user_res_int} четное")
            print("=" * 30)
        else:
            print("=" * 30)
            print(f"Число {user_res_int} нечетное")
            print("=" * 30)

    user_res = input("Введите число или команду Stop:")

print("=" * 30)
print("Программа завершена")
