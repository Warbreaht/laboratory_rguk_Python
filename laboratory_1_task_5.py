def is_prime(user_num):
    if user_num < 2:
        return False
    for i in range(2, int(user_num**0.5)):
        if user_num % i == 0:
            return False
    return True


user_res = input(
    "Здраствуйте!\nЭта программа определяет простое ли целое число или нет\nВведите число:"
)

while user_res != "Stop":
    if user_res.isdigit():
        user_res = int(user_res)
        if is_prime(user_res):
            print("Число простое")
            print("=" * 30)
        else:
            print("Число непростое")
            print("=" * 30)

    user_res = input("Введите число или команду Stop:")

print("=" * 30)
print("Программа завершена")
