# Entrega - Aplicacion Web Django

## Funcionalidad del sistema

La aplicacion implementa una tienda deportiva academica en Django.

- Modulo publico: catalogo de productos con filtro por categoria y formulario de contacto.
- Modulo privado 1: panel de indicadores protegido por inicio de sesion.
- Modulo privado 2: gestion de pedidos protegida por inicio de sesion.
- Administracion: modelos disponibles en `/admin/` para productos, pedidos, mensajes y perfiles.
- Base de datos: SQLite con migraciones y productos iniciales.

## Infografia generada con IA

Archivo incluido en:

```txt
docs/infografia_tienda_deportiva.svg
```

## Ejecucion local

En Windows:

```bat
setup_windows.bat
```

Usuario demo:

```txt
admin_demo / Demo12345
```

Ejecucion manual:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py crear_usuario_demo
python manage.py runserver 0.0.0.0:9000
```

Abrir:

```txt
http://localhost:9000/
```

## Ejecucion con Docker

```bash
copy .env.example .env
docker compose up --build
```

Abrir:

```txt
http://localhost:9000/
```

## URL del repositorio publico

Repositorio base usado:

```txt
https://github.com/ithan1985/django.git
```

Para entregar tu version publica, crea un repositorio publico en GitHub y ejecuta:

```bash
git remote remove origin
git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
git add .
git commit -m "Aplicacion Django tienda deportiva academica"
git push -u origin main
```

Despues reemplaza esta linea con la URL final:

```txt
https://github.com/TU_USUARIO/TU_REPOSITORIO
```
