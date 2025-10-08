from random import *

secret_num = randint(1, 100)
print(
    "Здраствуйте!\nЭта программа сгенировало случайнео целое число. Вам нужно отгадать егo"
)
while True:
    user_res = input("\nВведите число:")

    if user_res.isdigit():
        user_res = int(user_res)
        if user_res < secret_num:
            print("=" * 30)
            print("Слишком маленькое")
        if user_res > secret_num:
            print("=" * 30)
            print("Слишком большое")
        if user_res == secret_num:
            print("Правильно! Вы отгадали число.")
            break
