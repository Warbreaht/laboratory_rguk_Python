user_res = input(
    "Здраствуйте! Эта программа сумирует все введеные целые числа\nПрограмма ввыведет сумму чисел при команде Stop и завершится\nВведите число:"
)

user_int_col = []

while user_res != "Stop":
    if user_res.isdigit():
        user_int_col.append(int(user_res))

    user_res = input("Введите число:")
print("=" * 30)
print("Результат:", sum(user_int_col))
