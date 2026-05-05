# СОЗДАНИЕ ПОЛЬЗОВАТЕЛЯ:
# Код и ответ успешного создания уникального пользователя со всеми полями
user_creation_success_code = 200

# Код и ответ создания пользователя, который уже зарегистрирован
registered_user_creation_code = 403
registered_user_creation_response_body = {"success": False, "message": "User already exists"}

# Код и ответ создания пользователя, без одного из обязательных полей
user_creation_code_without_a_required_field = 403
user_creation_response_body_without_required_field = {"success": False, "message": "Email, password and name are required fields"}



# ЛОГИН ПОЛЬЗОВАТЕЛЯ:
# Код и ответ входа под существующим пользователем
successful_user_authorization_code = 200

# Код и ответ входа с неверным логином и паролем
Login_code_with_incorrect_username_and_password = 401
login_response_body_with_invalid_login_and_password = {"success": False, "message": "email or password are incorrect"}



# СОЗДАНИЕ ЗАКАЗА:
# Код и ответ создания заказа с авторизацией
order_creation_code_with_authorization = 200

# Код и ответ создания заказа без авторизации
code_for_creating_an_order_without_authorization = 200

# Код и ответ создания заказа с ингредиентами
code_for_creating_an_order_with_ingredients = 200

# Код и ответ создания заказа без ингредиентов
code_for_creating_an_order_without_ingredients = 400
order_creation_response_body_without_ingredients ={"success": False, "message": "Ingredient ids must be provided"}

# Код создания заказа с неверным хешем ингредиентов
order_creation_code_with_invalid_ingredient_hash = 500
