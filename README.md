# actividad_m7_l6

Proyecto CRUD de Libros con Django y PostgreSQL.

## Objetivo

Implementar un CRUD completo sobre un modelo **Libro** utilizando Django, PostgreSQL, ORM de Django, ModelForms, Templates y Bootstrap 5, con protección CSRF.

## Instalación

### 1. Crear entorno virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar PostgreSQL

Asegúrate de tener PostgreSQL instalado y ejecutándose. Luego crea la base de datos:

```bash
sudo -u postgres psql
CREATE DATABASE libreria;
CREATE USER usuario WITH PASSWORD '1234';
ALTER ROLE usuario SET client_encoding TO 'utf8';
ALTER ROLE usuario SET default_transaction_isolation TO 'read committed';
ALTER ROLE usuario SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE libreria TO usuario;
\q
```

La configuración de conexión ya está en `actividad_m7_l6/settings.py`:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "libreria",
        "USER": "usuario",
        "PASSWORD": "1234",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

### 4. Ejecutar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Ejecutar servidor

```bash
python manage.py runserver
```

Acceder a [http://127.0.0.1:8000/libros/](http://127.0.0.1:8000/libros/)

## Explicación del CRUD

### Modelo

El modelo `Libro` (`libros/models.py`) contiene los campos:

- `titulo` — CharField (max 100)
- `autor` — CharField (max 50)
- `anio` — IntegerField

### Formulario

`LibroForm` (`libros/forms.py`) es un `ModelForm` que genera automáticamente los campos del modelo y les asigna widgets de Bootstrap 5 con la clase `form-control`.

### Vistas

Todas las vistas se encuentran en `libros/views.py`:

| Vista | Método | Descripción |
|-------|--------|-------------|
| `listar_libros` | GET | Muestra todos los libros en una tabla |
| `crear_libro` | GET/POST | Muestra formulario vacío y guarda al enviar |
| `editar_libro` | GET/POST | Carga datos existentes por ID y actualiza |
| `eliminar_libro` | GET/POST | Muestra confirmación y elimina al confirmar |

### Protección CSRF

Todos los formularios incluyen `{% csrf_token %}` para proteger contra ataques CSRF. Django incluye el middleware `CsrfViewMiddleware` de forma predeterminada.

### URLs disponibles

| Ruta | Nombre | Descripción |
|------|--------|-------------|
| `/libros/` | `libros:listar` | Listado de libros |
| `/libros/crear/` | `libros:crear` | Crear nuevo libro |
| `/libros/editar/<int:id>/` | `libros:editar` | Editar libro existente |
| `/libros/eliminar/<int:id>/` | `libros:eliminar` | Eliminar libro |

## Estructura del proyecto

```
actividad_m7_l6/
├── actividad_m7_l6/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── libros/
│   ├── migrations/
│   │   └── __init__.py
│   ├── templates/
│   │   └── libros/
│   │       ├── base.html
│   │       ├── confirmar_eliminacion.html
│   │       ├── formulario_libro.html
│   │       └── listar_libros.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── manage.py
├── requirements.txt
└── README.md
```


# Reflexión

## ¿Cómo funciona el flujo completo de una operación CRUD?

El flujo de una operación CRUD comienza cuando el usuario accede a una URL. Esa URL dirige la solicitud a una vista, la cual se encarga de procesar la acción correspondiente, como crear, leer, actualizar o eliminar un registro. Si es necesario, la vista utiliza un formulario para validar la información y luego interactúa con el modelo mediante el ORM de Django para guardar o recuperar datos de la base de datos. Finalmente, la vista devuelve una respuesta mostrando una plantilla con la información actualizada.

## ¿Qué aprendiste sobre el enrutamiento y los parámetros dinámicos en URLs?

Aprendí que las URLs permiten dirigir las solicitudes del usuario a la vista adecuada. Además, los parámetros dinámicos, como `<int:id>`, sirven para identificar un registro específico y realizar acciones sobre él, por ejemplo editar o eliminar un libro. Esto facilita que una misma vista pueda trabajar con distintos registros sin necesidad de crear una ruta diferente para cada uno.