# retorna

## Descripción general
`retorna` es una aplicación web basada en **Django** con arquitectura **modular monolítica**, diseñada para el panel de administración y control de botellas. Proporciona una interfaz para monitorear y gestionar dispositivos y distribuidores, con una API REST mediante Django REST Framework.

## Arquitectura del sistema
### Monolítico Modular (Modular Monolith)
- **Nivel de proyecto (`retorna/`)**: Configuración centralizada, settings, URLs, WSGI/ASGI, routing raíz.
- **Nivel de aplicaciones (`dispositivos/`, `distribuidor/`)**: Módulos autónomos con sus propios modelos, views, admin, tests y migrations.
- **Nivel de paquete interno (`retorna/`)**: Paquete Django que contiene la configuración principal.
- **Comunicación**: Interfaz Django ORM compartida, vistas y templates comunes.
- **Ventajas**: Código organizado, separación de responsabilidades, más fácil mantener que un microsservicios temprano, más ordenado que un monólito plano.
- **Desafíos**: A medida que crece, pueden surgir dependencias circulares entre apps.

```
Proyecto retorna (raíz)
──────────────────────────────────────────────────────────────
manage.py                         # Entry point (raíz)
requirements.txt                  # Dependencias Python
README.md                         # Documentación
db.sqlite3                        # Base de datos (estructuras pending)
.gitignore                        # Archivos a ignorar en Git
──────────────────────────────────────────────────────────────
static/                           # Archivos estáticos (CSS, JS, imágenes)
  css/
    index.css
  images/
    isologo*.png/jpeg
    slide*.png/jpeg
    mdl.png
templates/                        # Plantillas HTML
  index.html                      # Página principal
  partials/
    base.html                     # Layout base
    footer.html
    navbar.html
──────────────────────────────────────────────────────────────
retorna/                          # Paquete Django (configuración interna)
  __init__.py                     # Marca paquete Python
  asgi.py                         # Configuración ASGI
  settings.py                     # Configuración central (DEBUG, INSTALLED_APPS, DB, etc.)
  urls.py                         # Enrutamiento raíz
  wsgi.py                         # Configuración WSGI
  views.py                        # Vista home (por definir)
──────────────────────────────────────────────────────────────
dispositivos/                     # App módulo 1 - gestión de dispositivos
  __init__.py
  admin.py
  apps.py
  models.py                       # Por definir - estructuras de BD pending
  views.py
  tests.py
  migrations/
    __init__.py
──────────────────────────────────────────────────────────────
distribuidor/                     # App módulo 2 - gestión de distribuidor
  __init__.py
  admin.py
  apps.py
  models.py                       # Por definir - estructuras de BD pending
  views.py
  tests.py
  migrations/
    __init__.py
```

## Características
- Panel de control intuitivo para el seguimiento de botellas.
- Módulo de dispositivos para registrar y visualizar información de dispositivos moviles git vinculados.
- Módulo de distribuidor para gestionar operaciones de distribución.
- API RESTful con Django REST Framework.
- Soporte para CORS.
- Interfaz responsiva con plantillas HTML y archivos estáticos.

## Tecnología stack
- **Arquitectura**: Django monólito modular
- **Backend**: Django 4.2.30
- **API**: Django REST Framework 3.15.2
- **CORS**: django-cors-headers 4.4.0
- **Base de datos**: SQLite3 (por definirse, estructuras pending)
- **Frontend**: HTML5, CSS3, imágenes estáticas
- **Entorno**: Python 3.8+ con entorno virtual `venv`

## Estructura del proyecto
```
/home/marcelo/Documentos/Proyectos/retorna
├── manage.py                # Script de gestión de Django (raíz)
├── requirements.txt         # Dependencias de Python
├── README.md                # Este archivo
├── db.sqlite3               # Base de datos SQLite (sin estructura definida)
├── .gitignore
├── static/
│   ├── css/
│   │   └── index.css
│   └── images/              # Imágenes utilizadas en el dashboard
│       ├── isologo*.png/jpeg
│       ├── slide*.png/jpeg
│       └── mdl.png
├── templates/
│   ├── index.html           # Página principal
│   └── partials/
│       ├── base.html
│       ├── footer.html
│       └── navbar.html
├── retorna/                 # Paquete proyecto Django (monolito modular)
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py          # Configuración (por definirse)
│   ├── urls.py              # Enrutamiento (por definirse)
│   └── views.py             # Vistas (por definir)
├── dispositivos/            # App módulo - gestión de dispositivos
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py            # Por definir - pending BD structures
│   ├── views.py
│   ├── tests.py
│   └── migrations/
│       └── __init__.py
├── distribuidor/            # App módulo - gestión de distribuidor
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py            # Por definir - pending BD structures
│   ├── views.py
│   ├── tests.py
│   └── migrations/
│       └── __init__.py
```

## Estado actual
✅ Proyecto renombrado de `DashboardBotella` a `retorna` a nivel de directorio.
✅ Arquitectura modular monolítica definida con 3 niveles (raíz, paquete Django, apps).
✅ Estructura de directorios clara con separación por responsabilidades.
⚠️ Sin modelos de base de datos definidos aún (pending: `dispositivos` y `distribuidor` - pending: crear `models.py`).
⚠️ Sin migraciones aplicadas (pending: `makemigrations` y `migrate`).
⚠️ Sin vistas API completas definidas (pending: views, serializers, urls).
🚀 Próximos pasos: Implementar modelos, definir estructuras de BD, crear migraciones, implementar vistas API.

## Dependencias
Consulta `requirements.txt` para la lista exacta:
```
asgiref==3.8.1
backports.zoneinfo==0.2.1
django==4.2.30
django-cors-headers==4.4.0
djangorestframework==3.15.2
sqlparse==0.5.5
typing-extensions==4.13.2
```

## Licencia
Aún no definida. Puedes usar este proyecto como base para tus propios desarrollos, atribuyendo el repositorio original si es necesario.
