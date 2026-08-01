import requests


API_URL = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"


def extract_currency_rates():
    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    data = extract_currency_rates()

    print(f"Jami {len(data)} ta valyuta topildi.")

    print(data[0])