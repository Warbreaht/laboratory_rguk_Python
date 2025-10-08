def check_correctness(user_res):
    if (
        user_res == "meters"
        or user_res == "kilometers"
        or user_res == "kilograms"
        or user_res == "grams"
        or user_res == "yards"
        or user_res == "miles"
        or user_res == "ounces"
        or user_res == "pounds"
    ):
        return True
    else:
        return False


def converter_measurement_units(user_mu_st, user_mu_en, user_quantity):

    if user_mu_st.lower() == user_mu_en.lower():
        return user_quantity

    elif user_mu_st.lower() == "meters":
        if user_mu_en.lower() == "kilometers":
            return 0.001 * user_quantity
        elif user_mu_en.lower() == "miles":
            return 0.000621 * user_quantity
        elif user_mu_en.lower() == "yards":
            return 1.09 * user_quantity

    elif user_mu_st.lower() == "kilometers":
        if user_mu_en.lower() == "meters":
            return 1000 * user_quantity
        elif user_mu_en.lower() == "miles":
            return 0.621371 * user_quantity
        elif user_mu_en.lower() == "yards":
            return 1093.61 * user_quantity

    elif user_mu_st.lower() == "miles":
        if user_mu_en.lower() == "meters":
            return 1609.34 * user_quantity
        elif user_mu_en.lower() == "kilometers":
            return 1.61 * user_quantity
        elif user_mu_en.lower() == "yards":
            return 1760 * user_quantity

    elif user_mu_st.lower() == "yards":
        if user_mu_en.lower() == "meters":
            return 0.9144 * user_quantity
        elif user_mu_en.lower() == "kilometers":
            return 0.000914 * user_quantity
        elif user_mu_en.lower() == "miles":
            return 0.000568 * user_quantity

    elif user_mu_st.lower() == "kilograms":
        if user_mu_en.lower() == "grams":
            return 1000 * user_quantity
        elif user_mu_en.lower() == "ounces":
            return 35.27 * user_quantity
        elif user_mu_en.lower() == "pounds":
            return 2.2 * user_quantity

    elif user_mu_st.lower() == "grams":
        if user_mu_en.lower() == "kilograms":
            return 0.001 * user_quantity
        elif user_mu_en.lower() == "ounces":
            return 0.035274 * user_quantity
        elif user_mu_en.lower() == "pounds":
            return 0.002205 * user_quantity

    elif user_mu_st.lower() == "ounces":
        if user_mu_en.lower() == "kilograms":
            return 0.02835 * user_quantity
        elif user_mu_en.lower() == "grams":
            return 28.35 * user_quantity
        elif user_mu_en.lower() == "pounds":
            return 0.0625 * user_quantity

    elif user_mu_st.lower() == "pounds":
        if user_mu_en.lower() == "kilograms":
            return 0.453592 * user_quantity
        elif user_mu_en.lower() == "grams":
            return 453.59 * user_quantity
        elif user_mu_en.lower() == "ounces":
            return 16 * user_quantity


user_res = input(
    "Hello!\nThis program converts one unit of measurement to another.\nmeters, kilometers, kilograms, grams, yards, miles, ounces, pounds\nPlease enter the unit of measurement: "
)

while user_res.upper() != "STOP":
    if check_correctness(user_res):
        user_mu_1 = user_res
        user_res = input("Enter the unit of measurement you want to convert to: ")
        while check_correctness(user_res) is False:
            user_res = input("Enter the unit of measurement you want to convert to: ")
        user_mu_2 = user_res
        while user_res.isdigit() is False:
            user_res = input("Enter the number of units of measurement: ")
        user_num = int(user_res)
        print(
            f"{user_mu_1} to {user_mu_2} in quantity {user_num} equally {converter_measurement_units(user_mu_1, user_mu_2, user_num)}"
        )
    user_res = input("Enter the unit of measurement you want to convert or stop: ")

print("the program is completed")
