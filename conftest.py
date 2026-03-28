import pytest
from data import USER_EMAIL, USER_PASSWORD
from methods.profile_methods import ProfileMethods
from methods.ingridients_methods import IngredientsMethods
from helpers import generate_user_data


@pytest.fixture
def login_existed_user():
    login_user = ProfileMethods().login_user(USER_EMAIL, USER_PASSWORD)
    return login_user


@pytest.fixture
def create_new_user():
    user_data = generate_user_data()
    create_user = ProfileMethods().create_user(user_data)
    return create_user


@pytest.fixture
def ingredient_list():
    ingridient_list = IngredientsMethods().get_ingredients()
    return ingridient_list

