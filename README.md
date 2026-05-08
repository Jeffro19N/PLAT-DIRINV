# PLAT DIRINV - Plataforma de Investigación UPEC

## Descripción del Proyecto

Esta es una aplicación web para la **Dirección de Investigación e Innovación ** de la Universidad Politécnica Estatal del Carchi (UPEC). La plataforma centraliza y gestiona las actividades de investigación científica, producción académica, innovación y transferencia tecnológica de la institución.

### Funcionalidades Principales
- **Página de Inicio**: Información general sobre la dirección y sus objetivos.
- **Producción Científica y Difusión Académica**: Gestión y consulta de la producción intelectual de la universidad.
- **Innovación y Transferencia**: Ecosistema de innovación, incubadora de empresas y proyectos tecnológicos.
- **Gestión de Proyectos**: Sistema integrado para la administración de proyectos de investigación.
- **Investigación Científica y Formativa**: Gestión de grupos de investigación, semilleros y programas de formación.

## Tecnologías Utilizadas

### Backend
- **Lenguaje**: Python 3.11.9
- **Framework**: Django 5.2.13
- **Base de Datos**: SQLite (db.sqlite3) - configurable para otros motores en producción

### Frontend
- **Lenguajes**: HTML5, CSS3, JavaScript
- **Framework CSS**: Tailwind CSS (CDN)
- **Fuentes**: Google Fonts (Newsreader, Public Sans), Material Symbols
- **Estilos**: Tema personalizado con colores institucionales (#006633 verde, #FCD34D amarillo)

## Estructura del Proyecto

```
PLAT DIRINV/
├── .vscode/                    # Configuración del editor VS Code
└── plat_dirinv/               # Proyecto Django principal
    ├── db.sqlite3             # Base de datos SQLite
    ├── main/                  # Aplicación principal Django
    │   ├── migrations/        # Migraciones de base de datos
    │   ├── __pycache__/       # Archivos compilados Python
    │   ├── admin.py           # Configuración del panel de administración
    │   ├── apps.py            # Configuración de la aplicación
    │   ├── models.py          # Modelos de datos (vacío por ahora)
    │   ├── tests.py           # Tests unitarios
    │   ├── urls.py            # URLs de la aplicación
    │   └── views.py           # Vistas (controladores)
    ├── plat_dirinv/           # Configuración del proyecto
    │   ├── __pycache__/       # Archivos compilados Python
    │   ├── asgi.py            # Configuración ASGI
    │   ├── settings.py        # Configuración principal del proyecto
    │   ├── urls.py            # URLs principales del proyecto
    │   └── wsgi.py            # Configuración WSGI
    ├── static/                # Archivos estáticos (CSS, JS, imágenes)
    └── templates/             # Plantillas HTML
        ├── base.html          # Plantilla base con layout común
        ├── navbar.html        # Barra de navegación compartida
        ├── production.html    # Página de Producción Científica
        ├── innovation.html    # Página de Innovación y Transferencia
        ├── projects.html      # Página de Gestión de Proyectos
        └── research.html      # Página de Investigación Formativa
```

## Archivos Esenciales y sus Funciones

### Configuración del Proyecto
- **`plat_dirinv/settings.py`**: Configuración global del proyecto Django (bases de datos, aplicaciones instaladas, middleware, etc.)
- **`plat_dirinv/urls.py`**: Definición de las rutas URL principales del proyecto
- **`plat_dirinv/asgi.py`** y **`plat_dirinv/wsgi.py`**: Configuración para despliegue ASGI/WSGI

### Aplicación Principal (main/)
- **`main/views.py`**: Contiene las funciones de vista que manejan las peticiones HTTP y devuelven respuestas. Define vistas para cada página:
  - `home()`: Vista de la página principal
  - `production()`: Vista de Producción Científica
  - `innovation()`: Vista de Innovación y Transferencia
  - `projects()`: Vista de Gestión de Proyectos
  - `research()`: Vista de Investigación Científica y Formativa
- **`main/urls.py`**: Define las rutas URL específicas de la aplicación main
- **`main/models.py`**: Modelos de datos (actualmente vacío, preparado para futuras funcionalidades con base de datos)
- **`main/admin.py`**: Configuración para el panel de administración de Django

### Plantillas (templates/)
- **`base.html`**: Plantilla base que incluye el layout común, estilos CSS, y estructura HTML básica
- **`navbar.html`**: Barra de navegación compartida entre todas las páginas, con enlaces a las secciones principales
- **Páginas específicas** (`production.html`, `innovation.html`, `projects.html`, `research.html`): Contienen el contenido específico de cada sección, heredando el layout de `base.html`

### Gestión
- **`manage.py`**: Script de línea de comandos para interactuar con el proyecto Django (migraciones, servidor de desarrollo, etc.)

## Instalación y Ejecución

### Prerrequisitos
- Python 3.11.9
- Django 5.2.13

### Pasos de Instalación
1. Clonar o descargar el proyecto
2. Navegar al directorio del proyecto: `cd plat_dirinv`
3. Instalar dependencias: `pip install django`
4. Ejecutar migraciones: `python manage.py migrate`
5. Iniciar servidor de desarrollo: `python manage.py runserver`

### Acceso
- URL principal: `http://127.0.0.1:8000/`
- Panel de administración: `http://127.0.0.1:8000/admin/` (requiere credenciales de superusuario)

## Desarrollo y Contribución

### Arquitectura
- **Patrón MVT**: Modelo-Vista-Template (equivalente Django al MVC)
- **Separación de responsabilidades**: Backend en Python/Django, frontend en HTML/CSS/JS
- **Reutilización**: Navbar compartida, plantillas base para consistencia

### Próximas Funcionalidades
- Integración con base de datos para gestión de usuarios y contenido dinámico
- Sistema de autenticación
- Panel de administración personalizado
- API REST para futuras integraciones

## Contacto
Proyecto desarrollado para la Universidad Politécnica Estatal del Carchi - Dirección de Investigación, Innovación y Transferencia Tecnológica.

Ejecución
cd "c:\Users\jonat\Desktop\PLAT DIRINV\plat_dirinv"
python manage.py runserver