def divide():
    print("=" * 30)
    print("Выбрана операция деления.")

    user_int_1 = input("Введите первое число:")
    while user_int_1.isdigit() is False:
        user_int_1 = input("Введите первое число:")

    user_int_2 = input("Введите второе число:")
    while user_int_2.isdigit() is False:
        user_int_2 = input("Введите второе число:")

    div_user_int = int(user_int_1) / int(user_int_2)
    return div_user_int


def multiply():
    print("=" * 30)
    print("Выбрана операция умножения.")

    user_int_1 = input("Введите первое число:")
    while user_int_1.isdigit() is False:
        user_int_1 = input("Введите первое число:")

    user_int_2 = input("Введите второе число:")
    while user_int_2.isdigit() is False:
        user_int_2 = input("Введите второе число:")

    mult_user_int = int(user_int_1) * int(user_int_2)
    return mult_user_int


def subtraction():
    print("=" * 30)
    print("Выбрана операция вычитания.")

    user_int_1 = input("Введите первое число:")
    while user_int_1.isdigit() is False:
        user_int_1 = input("Введите первое число:")

    user_int_2 = input("Введите второе число:")
    while user_int_2.isdigit() is False:
        user_int_2 = input("Введите второе число:")

    subt_user_int = int(user_int_1) - int(user_int_2)
    return subt_user_int


def addition():
    print("=" * 30)
    print("Выбрана операция сложения.")

    user_int_1 = input("Введите первое число:")
    while user_int_1.isdigit() is False:
        user_int_1 = input("Введите первое число:")

    user_int_2 = input("Введите второе число:")
    while user_int_2.isdigit() is False:
        user_int_2 = input("Введите второе число:")

    sum_user_int = int(user_int_1) + int(user_int_2)
    return sum_user_int


user_resp = input(
    "Здраствуйте!\nЭта программа может складывать, вычитать, умножать и делить два целыйх числа.\nПожалуйста выберите и введите операцию:\n+ / сложение\n- / вычитание\n* / умножение\n/ / деление\nВводить сюда:"
)

while user_resp != "Stop":
    if user_resp == "+":
        print(addition())
    elif user_resp == "-":
        print(subtraction())
    elif user_resp == "*":
        print(multiply())
    elif user_resp == "/":
        print(divide())

    user_resp = input(
        "==============================\nПрограмму можно завершить, написав Stop\nВыберите следуещию операцию:"
    )

print("==============================\nПрограмма завершена")
