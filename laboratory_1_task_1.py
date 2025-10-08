def check_correctness(user_time):
    count = 0
    if len(user_time) != 5:
        return False
    if (
        user_time[:2].isdigit() is True
        and user_time[2] == ":"
        and user_time[3:].isdigit() is True
    ):
        count += 1
    else:
        return False

    if int(user_time[:2]) <= 23 and int(user_time[3:]) <= 59:
        count += 1
    else:
        return False

    if count == 2:
        return True


def converter_minutes(user_time_list):
    user_time_start = user_time_list[0].split(":")
    user_time_end = user_time_list[1].split(":")

    user_time_st_min = int(user_time_start[0]) * 60 + int(user_time_start[1])
    user_timr_en_min = int(user_time_end[0]) * 60 + int(user_time_end[1])
    user_time_min_collect = [user_time_st_min, user_timr_en_min]

    return user_time_min_collect


user_res_1 = input(
    "Здраствуйте!\nЭта программа опредляет продолжительность какого-либо события\nВведите время на начала и окончания в формате чч:мм\nСобытие началось в: "
)

while user_res_1.upper() != "OSTP":
    user_time_collect = []
    if check_correctness(user_res_1):
        user_time_collect.append(user_res_1)
        user_res_2 = input("Введите время окончания события: ")
        while check_correctness(user_res_2) is False:
            user_res_2 = input("Введите время окончания события: ")
        user_time_collect.append(user_res_2)
        user_time_collect_min = converter_minutes(user_time_collect)

        if user_time_collect_min[0] < user_time_collect_min[1]:
            user_time = user_time_collect_min[1] - user_time_collect_min[0]
            print(f"Событие продлилось {user_time // 60}:{user_time % 60}")
        if user_time_collect_min[0] > user_time_collect_min[1]:
            user_time = (1440 - user_time_collect_min[0]) + user_time_collect_min[1]
            print(f"Событие продлилось {user_time // 60}:{user_time % 60}")

    user_res_1 = input(
        "Введите время начала события в формате чч:мм или команду Stop: "
    )

print("Программа завершенна")
