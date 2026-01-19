import pytest
from methods.profile_methods import ProfileMethods
from methods.order_methods import OrderMethods
from data import USER_EMAIL, USER_PASSWORD, USER_DATA, USER_EMAIL_FORBIDDEN
from helpers import (
    generate_user_data,
    generate_order_data,
    corrupted_order_data,
    create_user_with_order,
    create_user_with_order_with_logout,
)


class TestOrderMethods:
    pass
    # Test Creating orders

    # def test_create_order_auth_success(self, create_new_user, ingredient_list):
    #     order_data = generate_order_data(ingredient_list[1])
    #     create_order = OrderMethods().create_order(
    #         ingredient_ids=order_data, token=create_new_user[1]["accessToken"]
    #     )
    #     assert create_order[0] == 200

    # def test_create_order_not_auth_success(self, ingredient_list):
    #     order_data = generate_order_data(ingredient_list[1])
    #     create_order = OrderMethods().create_order(ingredient_ids=order_data)
    #     assert create_order[0] == 200

    # def test_create_order_without_ingridients_fail(self, create_new_user):
    #     create_order = OrderMethods().create_order(
    #         token=create_new_user[1]["accessToken"]
    #     )
    #     assert create_order[0] == 400

    # def test_create_order_with_incirrect_ingridients_hash_fail(
    #     self, create_new_user, ingredient_list
    # ):
    #     order_data = corrupted_order_data(ingredient_list[1])
    #     create_order = OrderMethods().create_order(
    #         ingredient_ids=order_data, token=create_new_user[1]["accessToken"]
    #     )
    #     assert create_order[0] == 500

    # Test getting orders with auth
    # def test_get_auth_user_orders_success(self, create_new_user, ingredient_list):
    #     user = create_user_with_order(create_new_user, ingredient_list)
    #     get_orders = OrderMethods().get_user_orders(user["token"])
    #     assert (
    #         get_orders[0] == 200
    #         and get_orders[1]["orders"][0]["number"] == user["order_number"]
    #     )

    # Test getting orders without auth
    # def test_get_not_auth_user_orders_fail(self, create_new_user, ingredient_list):
    #     user = create_user_with_order_with_logout(create_new_user, ingredient_list)
    #     get_orders = OrderMethods().get_user_orders(user["token"])
    #     assert get_orders[0] == 200
