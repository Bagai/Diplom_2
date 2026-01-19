import random
import string
from methods.order_methods import OrderMethods
from methods.profile_methods import ProfileMethods


def generate_user_data():

    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = "".join(random.choice(letters) for i in range(length))
        return random_string

    email = generate_random_string(10)
    password = generate_random_string(10)
    name = generate_random_string(10)

    generate_user_data = {}

    generate_user_data["email"] = f"{email}@test.com"
    generate_user_data["password"] = password
    generate_user_data["name"] = name

    return generate_user_data


def clear_token(token):
    token = token.replace("Bearer ", "")
    return token


def generate_order_data(ingridient_list):
    order_data = []
    temp_dict = {}
    for item in ingridient_list["data"]:
        if item["type"] not in temp_dict.keys():
            temp_dict[item["type"]] = []
            temp_dict[item["type"]].append(item)
        else:
            temp_dict[item["type"]].append(item)
    order_data.append(random.choice(temp_dict["bun"])["_id"])
    for i in range(random.randint(1, 10)):
        order_data.append(random.choice(temp_dict["main"])["_id"])
    for i in range(random.randint(1, 3)):
        order_data.append(random.choice(temp_dict["sauce"])["_id"])
    return order_data


def corrupted_order_data(ingridient_list):
    order_data = generate_order_data(ingridient_list)
    corrupted_order_data_list = []
    for element in order_data:
        corrupted_order_data_list.append(element[:-1])
    print(order_data, corrupted_order_data_list, sep="\n")
    return corrupted_order_data_list


def create_user_with_order(create_new_user=None, ingredient_list=None):
    order_data = generate_order_data(ingredient_list[1])
    create_order = OrderMethods().create_order(
        ingredient_ids=order_data, token=create_new_user[1]["accessToken"]
    )
    return_value = {
        "token": create_new_user[1]["accessToken"],
        "ingridient_list": ingredient_list[1],
        "order_number": create_order[1]["order"]["number"],
    }
    return return_value


def create_user_with_order_with_logout(
    create_new_user_data=None, ingredient_list_data=None
):
    order_data = generate_order_data(ingredient_list_data[1])
    create_order = OrderMethods().create_order(
        ingredient_ids=order_data, token=create_new_user_data[1]["accessToken"]
    )
    return_value = {
        "token": create_new_user_data[1]["accessToken"],
        "ingridient_list": ingredient_list_data[1],
        "order_number": create_order[1]["order"]["number"],
    }
    ProfileMethods().logout_user(refresh_token=create_new_user_data[1]["refreshToken"])
    return return_value
