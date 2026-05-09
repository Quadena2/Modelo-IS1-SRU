# Proyecto IS1 — Backend con FastAPI

Sistema backend desarrollado con FastAPI, SQLAlchemy y MySQL. Este proyecto implementa una arquitectura en capas (presentación, negocio, datos) con autenticación JWT (pendiente) y envío de correos (pendiente).

---

## Tecnologías utilizadas

- **Python 3.11+**
- **FastAPI 0.115.0** — Framework web
- **SQLAlchemy 2.0.36** — ORM para base de datos
- **PyMySQL 1.1.1** — Conector MySQL
- **Pydantic 2.13.4** — Validación de datos
- **PyJWT 2.12.1** — Autenticación JWT
- **fastapi-mail 1.5.8** — Envío de correos
- **bcrypt 5.0.0** — Hash de contraseñas
- **Uvicorn 0.30.6** — Servidor ASGI

---

## Requisitos previos

Asegúrate de tener instalado:

- [Python 3.11 o superior](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- [MySQL](https://dev.mysql.com/downloads/) (corriendo localmente o en servidor)

---

## Instalación

### 1. Clonar el repositorio

git clone https://github.com/Quadena2/Modelo-IS1-SRU.git
cd Modelo-IS1-SRU

### 2. Crear el entorno virtual

python -m venv .venv

### 3. Activar el entorno virtual

Windows:
.venv\Scripts\activate

macOS / Linux:
source .venv/bin/activate

### 4. Instalar dependencias

pip install -r requirements.txt

### 5. Configurar variables de entorno

Crea un archivo .env en la raíz del proyecto con el siguiente contenido:

# Base de datos
DB_HOST=localhost
DB_PORT=3306
DB_NAME=nombre_de_tu_bd
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña

# JWT
SECRET_KEY=clave_secreta_muy_segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Correo (fastapi-mail) (pendiente)
MAIL_USERNAME=tu_correo@gmail.com
MAIL_PASSWORD=tu_contraseña_de_app
MAIL_FROM=tu_correo@gmail.com
MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com
MAIL_STARTTLS=True
MAIL_SSL_TLS=False

### 6. Levantar el servidor

python -m uvicorn main:app --reload

Las tablas de la base de datos se crean automáticamente al iniciar el servidor.

La API estará disponible en:     http://127.0.0.1:8000
Documentación interactiva en:   http://127.0.0.1:8000/docs

---

## Estructura del proyecto

Proyecto_IS1/
├── main.py                  # Punto de entrada de la aplicación
├── requirements.txt         # Dependencias del proyecto
├── .env                     # Variables de entorno (NO subir a Git)
├── .gitignore
├── src/
│   ├── datos/
│   │   ├── modelos/         # Modelos SQLAlchemy (tablas de BD)
│   │   └── repositorios/    # Lógica de acceso a datos
│   ├── negocio/
│   │   ├── dtos/            # DTOs con Pydantic (entrada/salida)
│   │   └── servicios/       # Lógica de negocio
│   └── presentacion/
│   |   └── rutas/           # Endpoints de la API (routers)
│   ├── interfaz/            # Interfaz Grafica de Usuario
│   │   ├── css/             # Hojas de estilo para las interfaces (index, registro, usuarios, rol)
│   │   ├── js/              # Js de las interfaces
│   │   └── paginas/         # Interfaces Graficas
└── README.md

---
## Contribuir al proyecto

1. Obtén la última versión:
   git pull origin main

2. Crea una rama para tu funcionalidad:
   git checkout -b feature/nombre-funcionalidad

3. Haz commit de tus cambios:
   git add .
   git commit -m "feat: descripción de lo que agregaste"

4. Sube tu rama:
   git push origin feature/nombre-funcionalidad

5. Abre un Pull Request en GitHub hacia la rama main.

---

## Notas importantes

- Nunca subas el archivo .env al repositorio. Ya está incluido en .gitignore.
- Nunca subas la carpeta .venv/. Cada integrante crea la suya localmente.
- Si agregas nuevas dependencias, regenera el requirements.txt:
  pip freeze > requirements.txt
- Si modificas o agregas modelos SQLAlchemy, los cambios se aplican
  automáticamente la próxima vez que levantes el servidor.

---

## Solución de problemas comunes

Error de conflicto en requirements.txt:
Usa exactamente las versiones especificadas. No modifiques versiones
sin revisar compatibilidad.

Error de conexión a la base de datos:
Verifica que MySQL esté corriendo y que las credenciales en .env sean correctas.

Puerto 8000 en uso:
python -m uvicorn main:app --reload --port 8001
