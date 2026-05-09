# Proyecto IS1 — Backend con FastAPI

Sistema backend desarrollado con FastAPI, SQLAlchemy y MySQL. Implementa una arquitectura en capas (presentación, negocio, datos) con autenticación JWT *(pendiente)* y envío de correos *(pendiente)*.

---

## 🛠️ Tecnologías utilizadas

| Librería | Versión | Uso |
|---|---|---|
| FastAPI | 0.115.0 | Framework web |
| SQLAlchemy | 2.0.36 | ORM para base de datos |
| PyMySQL | 1.1.1 | Conector MySQL |
| Pydantic | 2.13.4 | Validación de datos |
| PyJWT | 2.12.1 | Autenticación JWT |
| fastapi-mail | 1.5.8 | Envío de correos |
| bcrypt | 5.0.0 | Hash de contraseñas |
| Uvicorn | 0.30.6 | Servidor ASGI |

---

## ✅ Requisitos previos

- [Python 3.11 o superior](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- [MySQL](https://dev.mysql.com/downloads/) corriendo localmente o en servidor

---

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/Quadena2/Modelo-IS1-SRU.git
cd Modelo-IS1-SRU
```

### 2. Crear el entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

**Windows:**
```powershell
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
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

# Correo — pendiente de implementación
MAIL_USERNAME=tu_correo@gmail.com
MAIL_PASSWORD=tu_contraseña_de_app
MAIL_FROM=tu_correo@gmail.com
MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com
MAIL_STARTTLS=True
MAIL_SSL_TLS=False
```

### 6. Levantar el servidor

```bash
python -m uvicorn main:app --reload
```

> Las tablas de la base de datos se crean automáticamente al iniciar el servidor.

- API disponible en: `http://127.0.0.1:8000`
- Documentación Swagger en: `http://127.0.0.1:8000/docs`

---

## 📁 Estructura del proyecto

```text
Modelo-IS1-SRU/
├── main.py                  # Punto de entrada
├── requirements.txt         # Dependencias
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
│       ├── rutas/           # Endpoints de la API (routers)
│       └── interfaz/
│           ├── css/         # Hojas de estilo
│           ├── js/          # Scripts JavaScript
│           └── paginas/     # Interfaces gráficas HTML
└── README.md
```

---

## 🔄 Flujo de datos

```text
Cliente (JSON)
    ↓
Rutas          → recibe DTO de entrada
    ↓
Servicios      → valida y procesa la lógica
    ↓
Repositorios   → consulta/guarda en la BD
    ↓
Servicios      → devuelve DTO de respuesta
    ↓
Cliente (JSON)
```

---

## 🤝 Contribuir al proyecto

1. Obtén la última versión:
```bash
git pull origin main
```

2. Crea una rama para tu funcionalidad:
```bash
git checkout -b feature/nombre-funcionalidad
```

3. Haz commit de tus cambios:
```bash
git add .
git commit -m "feat: descripción de lo que agregaste"
```

4. Sube tu rama:
```bash
git push origin feature/nombre-funcionalidad
```

5. Abre un **Pull Request** en GitHub hacia la rama `main`.

---

## ⚠️ Notas importantes

- **Nunca subas `.env`** al repositorio; ya está en `.gitignore`.
- **Nunca subas `.venv/`**; cada integrante crea la suya localmente.
- Si agregas nuevas dependencias, regenera el archivo:
```bash
pip freeze > requirements.txt
```
- Los cambios en modelos SQLAlchemy se aplican automáticamente al reiniciar el servidor.

---

## 🔧 Solución de problemas

**Conflicto en `requirements.txt`:**  
Usa exactamente las versiones especificadas. No cambies versiones sin revisar compatibilidad.

**Error de conexión a la base de datos:**  
Verifica que MySQL esté corriendo y que las credenciales en `.env` sean correctas.

**Puerto 8000 en uso:**  
```bash
python -m uvicorn main:app --reload --port 8001
```
