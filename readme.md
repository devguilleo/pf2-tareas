# PFO2 – Programación: Sistema de Gestión de Tareas


**Materia:** Programación sobre redes  

**Alumno:** Juan Guillermo Oliver 

**Docente:** Alan Portillo  


Este proyecto implementa un **servidor web con Flask** que permite:

- Registrar usuarios con contraseñas **hasheadas**.
- Validar credenciales de login.
- Mostrar una página HTML simple en `/tareas`.

## Requisitos

- Python 3.10 o superior
- Librerías a isntalar:

  pip install flask werkzeug

## Ejecución

Clonar o descargar este repositorio.

(Opcional) Borrar la base pfo2.db si existe, para iniciar limpio.

Ejecutar el servidor:

python server.py

El servidor corre en: http://127.0.0.1:5000

## Pruebas y capturas de pantalla


Usando VSCode abrir la pestaña Thunder Client

Crear una nueva request:

Endpoint: Registro de usuario

Método: POST

URL: http://127.0.0.1:5000/registro

Body JSON:

{
  "usuario": "juan",
  "password": "1234"
}

Click en Send → deberías ver la respuesta:

{
  "mensaje": "Usuario registrado con éxito"
}
![Registro exitoso](imagenes/registro.png)

Endpoint: Login

Método: POST

URL: http://127.0.0.1:5000/login

Body JSON:

{
  "usuario": "juan",
  "password": "1234"
}

Click en Send → deberías ver la respuesta:

{
  "mensaje": "Bienvenido juan!",
  "usuario_id": 1
}
![Login exitoso](imagenes/login.png)

Endpoint: Página de tareas

Método: GET

URL: http://127.0.0.1:5000/tareas

Respuesta: una página HTML de bienvenida.

![Página HTML](imagenes/tareas.png)

## ¿Por qué se deben hashear las contraseñas?

Guardar contraseñas en texto plano es muy inseguro.

Si un atacante accede a la base de datos, vería todas las contraseñas.

Con hashing, solo se almacena una versión irreversible (ej. SHA256 con salt), y 

no se puede recuperar la contraseña original fácilmente, lo que protege a los 

usuarios aunque la base se filtre.

Se suelen usar funciones de hashing seguras como bcrypt o PBKDF2.

## ¿Por qué usar SQLite en este proyecto?

Es ligero y portable (se guarda en un solo archivo .db).

No requiere instalar ni configurar un servidor de base de datos.

Es ideal para proyectos pequeños y prototipos como este.

Viene soportado nativamente en Python (sqlite3).