import random
import string

BASE_URL = "https://stellarburgers.education-services.ru/api"
AUTH_URL = "/auth"
ORDERS_URL = "/orders"


def generating_credentials():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    email = generate_random_string(10)
    password = generate_random_string(10)
    name = generate_random_string(10)
    payload = {
        "email": f'{email}@yandex.ru',
        "password": password,
        "name": name
    }
    return payload

def auth_miss_name_credentials():
    data = {
            "email": "test-data@yandex.ru",
            "password": "password"
    }
    return data

def add_prefix_for_data(data: dict):
    return {k: f"{k}{v}" for k, v in data.items()}

def ingredients():
    data = {"ingredients": [
                            "61c0c5a71d1f82001bdaaa6d",
                            "61c0c5a71d1f82001bdaaa6f"
                            ]
    }
    return data

def empty_ingredients():
    data = {"ingredients": []
            }
    return data

def ingredients_incorrect_hash():
    data = {"ingredients": [
                            "11c0c5a71d1f82001bdaaa6d",
                            "11c0c5a71d1f82001bdaaa6f"
                            ]
    }
    return data
