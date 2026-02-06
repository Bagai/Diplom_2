import pytest
from methods.profile_methods import ProfileMethods
from data import USER_EMAIL, USER_PASSWORD, USER_DATA, USER_EMAIL_FORBIDDEN, already_created, required_dields, incorrect_login, unauthorised, email_already_exist
from helpers import generate_user_data


class TestProfileMethods:
    pass
    # Test user creation

    def test_create_user_success(self):
        user_data = generate_user_data()
        create_user = ProfileMethods().create_user(user_data)
        assert create_user[0] == 200

    # -------------------------------------------

    def test_create_user_already_existed_credentials(self):
        user_data = generate_user_data()
        create_user = ProfileMethods().create_user(USER_DATA)
        assert create_user[0] == 403 and create_user[1]["message"] == already_created

    # -------------------------------------------

    def test_create_user_without_filling_email(self):
        user_data = generate_user_data()
        del user_data["email"]
        create_user = ProfileMethods().create_user(user_data)
        assert create_user[0] == 403 and create_user[1]["message"] == required_dields

    def test_create_user_without_filling_password(self):
        user_data = generate_user_data()
        del user_data["password"]
        create_user = ProfileMethods().create_user(user_data)
        assert create_user[0] == 403 and create_user[1]["message"] == required_dields

    def test_create_user_without_filling_name(self):
        user_data = generate_user_data()
        del user_data["name"]
        create_user = ProfileMethods().create_user(user_data)
        assert create_user[0] == 403 and create_user[1]["message"] == required_dields

    # Test login user

    def test_login_success(self):
        login_user = ProfileMethods().login_user(USER_EMAIL, USER_PASSWORD)
        assert login_user[0] == 200

    # -------------------------------------------

    def test_login_fail_without_email(self):
        login_user = ProfileMethods().login_user(USER_PASSWORD)
        assert login_user[0] == 401  and login_user[1]["message"] == incorrect_login

    def test_login_fail_without_password(self):
        login_user = ProfileMethods().login_user(USER_EMAIL)
        assert login_user[0] == 401 and login_user[1]["message"] == incorrect_login

    def test_login_fail_without_email_and_password(self):
        login_user = ProfileMethods().login_user()
        assert login_user[0] == 401 and login_user[1]["message"] == incorrect_login

    # -------------------------------------------

    # Test Update user data

    def test_update_user_data_email_success(self, create_new_user):
        new_user_data = generate_user_data()
        update_user_data = ProfileMethods().update_user_info(
            create_new_user[1]["accessToken"], new_user_data["email"]
        )
        assert update_user_data[0] == 200

    def test_update_user_data_name_success(self, create_new_user):
        new_user_data = generate_user_data()
        update_user_data = ProfileMethods().update_user_info(
            create_new_user[1]["accessToken"], new_user_data["name"]
        )
        assert update_user_data[0] == 200

    def test_update_user_data_password_success(self, create_new_user):
        new_user_data = generate_user_data()
        update_user_data = ProfileMethods().update_user_info(
            create_new_user[1]["accessToken"], new_user_data["password"]
        )
        assert update_user_data[0] == 200

    # -------------------------------------------

    def test_update_user_data_email_unauthorised_false(self, create_new_user):
        new_user_data = generate_user_data()
        update_user_data = ProfileMethods().update_user_info(
            email=new_user_data["email"]
        )
        assert update_user_data[0] == 401 and update_user_data[1]["message"] == unauthorised

    def test_update_user_data_name_unauthorised_false(self, create_new_user):
        new_user_data = generate_user_data()
        update_user_data = ProfileMethods().update_user_info(name=new_user_data["name"])
        assert update_user_data[0] == 401 and update_user_data[1]["message"] == unauthorised

    def test_update_user_data_password_unauthorised_false(self, create_new_user):
        new_user_data = generate_user_data()
        update_user_data = ProfileMethods().update_user_info(
            password=new_user_data["password"]
        )
        assert update_user_data[0] == 401 and update_user_data[1]["message"] == unauthorised

    # # -------------------------------------------

    def test_update_user_data_email_unauthorised_true(self, create_new_user):
        print(create_new_user[1]["user"]["email"])
        update_user_data = ProfileMethods().update_user_info(
            token=create_new_user[1]["accessToken"],
            email=USER_EMAIL_FORBIDDEN,
        )
        assert update_user_data[0] == 403 and update_user_data[1]["message"] == email_already_exist


# Logout user


    def test_logout_success(self, login_existed_user):
        logout_user = ProfileMethods().logout_user(login_existed_user[1]["refreshToken"])
        assert logout_user[0] == 200


    def test_logout_fail_without_token(self):
        logout_user = ProfileMethods().logout_user()
        assert logout_user[0] == 404 
