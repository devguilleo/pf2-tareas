import requests

BASE_URL = "http://127.0.0.1:5000"

def registrar_usuario():
    usuario = input("Ingrese nombre de usuario: ")
    password = input("Ingrese password: ")
    data = {"usuario": usuario, "password": password}
    try:
        r = requests.post(f"{BASE_URL}/registro", json=data)
        print("Respuesta:", r.json())
    except requests.exceptions.RequestException as e:
        print("Error al conectar con el servidor:", e)

def login():
    usuario = input("Ingrese nombre de usuario: ")
    password = input("Ingrese password: ")
    data = {"usuario": usuario, "password": password}
    try:
        r = requests.post(f"{BASE_URL}/login", json=data)
        print("Respuesta:", r.json())
    except requests.exceptions.RequestException as e:
        print("Error al conectar con el servidor:", e)

def ver_tareas():
    try:
        r = requests.get(f"{BASE_URL}/tareas")
        print("Respuesta (HTML):")
        print(r.text)
    except requests.exceptions.RequestException as e:
        print("Error al conectar con el servidor:", e)

def menu():
    while True:
        print("\n--- Cliente API Tareas ---")
        print("1. Registrar usuario")
        print("2. Login")
        print("3. Ver página de tareas")
        print("4. Salir")
        opcion = input("Elija una opción: ")

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            login()
        elif opcion == "3":
            ver_tareas()
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    menu()

