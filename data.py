BASE_URL = "https://stellarburgers.education-services.ru/api"

USER_EMAIL = "test_bag_den_43@test.ru"
USER_PASSWORD = "123456_Qq"
USER_NAME = "Денис"
USER_DATA = {"email": USER_EMAIL, "password": USER_PASSWORD, "name": USER_NAME}
USER_EMAIL_FORBIDDEN = "wulvngxtfi@test.com"
# success responces?

SUCCESS_LOGOUT = {"success": True, "message": "Successful logout"}

# error messages
already_created = "User already exists"
required_dields = "Email, password and name are required fields"
incorrect_login = "email or password are incorrect"
unauthorised = "You should be authorised"
email_already_exist = "User with such email already exists"
no_ingridient = "Ingredient ids must be provided"