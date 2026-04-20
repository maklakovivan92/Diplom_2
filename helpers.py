import random
import string

# Генерация рандомной строки
def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))


# Генерация payload с: емайл, пароль, имя
def generate_payload_email_password_name():
    payload = {
    "email": f"{generate_random_string(10)}@gmail.com",
    "password": generate_random_string(10),
    "name": generate_random_string(10)
    }
    return payload


# payload для тестов
def build_user_payload(email, password, name):
    return {"email": email, "password": password, "name": name}


# Генерация payload с: пароль, имя 
def generate_payload_password_name():
    payload = {
    "password": generate_random_string(10),
    "name": generate_random_string(10)
    }
    return payload


# Генерация payload с: емейл, имя 
def generate_payload_email_name():
    payload = {
    "email": f"{generate_random_string(10)}@gmail.com",
    "name": generate_random_string(10)
    }
    return payload


# Генерация payload с: емейл, пароль 
def generate_payload_email_password():
    payload = {
    "email": f"{generate_random_string(10)}@gmail.com",
    "password": generate_random_string(10)
    }
    return payload


# Генерация емейл, пароль 
email_bad = f"{generate_random_string(10)}@gmail.com"
password_bad = generate_random_string(10)

