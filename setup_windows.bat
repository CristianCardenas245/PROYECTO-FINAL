@echo off
setlocal

echo Preparando Tienda Deportiva Academica...

if not exist .env (
    copy .env.example .env > nul
)

if not exist venv (
    py -3 -m venv venv
)

call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py crear_usuario_demo

echo.
echo Aplicacion lista.
echo URL: http://127.0.0.1:9000/
echo Usuario privado: admin_demo
echo Clave: Demo12345
echo.
python manage.py runserver 0.0.0.0:9000
