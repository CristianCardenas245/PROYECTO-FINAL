# Tienda Deportiva Academica - Django ECCI

Aplicacion web en Python con Django basada en el repositorio `https://github.com/ithan1985/django.git`.

## Modulos incluidos

- Publico: catalogo deportivo con filtro por categoria y formulario de contacto.
- Privado 1: panel de indicadores con productos, inventario, pedidos y mensajes.
- Privado 2: gestion de pedidos con registro, estado y total calculado.

## Ejecutar localmente

En Windows, la forma mas rapida es:

```bat
setup_windows.bat
```

Usuario demo para modulos privados:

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

Abrir `http://localhost:9000/`.

## Ejecutar con Docker

```bash
copy .env.example .env
docker compose up --build
```

Abrir `http://localhost:9000/`.

## Entrega

La descripcion de entrega y la infografia se encuentran en:

- `ENTREGA.md`
- `docs/infografia_tienda_deportiva.svg`
- `PDT: Me toco usar el otro proyecto B pq el de mi hermana me esta generando varios errores y se me va mas tiempo jsjsjsjs, cualquier cosa que lo termine lo estaria subiendo para opiniones y sugerencias`
  
