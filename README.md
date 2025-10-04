# M6_AE6_ABP – Plataforma de Gestión de Productos (Django)

Proyecto evaluado: Panel administrativo para gestionar **Productos** con **permisos y grupos**.

## Stack
- Python 
- Django 

## Features
- Modelo `Product` con: nombre, descripción, precio, stock, fecha de creación.
- Panel **Django Admin** personalizado (búsqueda, filtros, columnas).
- Control de permisos por **grupos**:
  - **Administradores**: ver / agregar / editar / **eliminar**.
  - **Gestores de Productos**: ver / agregar / editar (sin eliminar).
  - **Solo Lectura**: ver únicamente.
- Seed de datos (grupos, permisos y usuarios de prueba).
- Tests de permisos.

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
```

### Crear superusuario (Acceso Total)
```bash
python manage.py create superuser
```
### Seed de grupos/usuarios
```bash
python manage seed_roles
```
esto crea los usuarios :
- ``admin_group`` / ``Admin1234!`` (grupo Administradores)
- ``manager_group `` / ``Manager1234!`` (grupo Gesores)
- ``viewer_group`` / ``viewer1234!`` (Solo Lectura)

### Ejecutar 
```bash 
python manage.py runserver
```


⌨️ con ❤️ por [Abraham Lillo](https://github.com/toffycaluga)