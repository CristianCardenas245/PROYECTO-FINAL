# Generated for the ECCI delivery project.

import django.db.models.deletion
from django.db import migrations, models


def cargar_productos(apps, schema_editor):
    Producto = apps.get_model('myapp', 'Producto')
    productos = [
        ('Prensa de piernas', 'maquinas', 2500000, 6, 'Equipo de fuerza para entrenamiento de tren inferior.', True),
        ('Maquina de remo', 'maquinas', 2740000, 4, 'Cardio y espalda en un equipo compacto para gimnasio.', True),
        ('Caminadora electrica', 'maquinas', 2290000, 5, 'Equipo cardiovascular con control de velocidad e inclinacion.', False),
        ('Bicicleta estatica', 'maquinas', 2500000, 8, 'Bicicleta para rutinas de resistencia de bajo impacto.', False),
        ('Jaula de potencia', 'maquinas', 2500000, 3, 'Estacion robusta para sentadilla, press y peso libre.', True),
        ('Camisa oversize deportiva', 'ropa', 80000, 30, 'Prenda comoda para entrenamiento y uso casual.', True),
        ('Jogger cargo', 'ropa', 120000, 24, 'Pantalon deportivo con bolsillos funcionales.', True),
        ('Set de entrenamiento', 'ropa', 150000, 18, 'Conjunto ligero para rutinas de alta movilidad.', False),
    ]
    Producto.objects.bulk_create([
        Producto(
            nombre=nombre,
            categoria=categoria,
            precio=precio,
            stock=stock,
            descripcion=descripcion,
            destacado=destacado,
        )
        for nombre, categoria, precio, stock, descripcion, destacado in productos
    ])


class Migration(migrations.Migration):

    dependencies = [
        ('myapp', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='MensajeContacto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=120)),
                ('email', models.EmailField(max_length=254)),
                ('mensaje', models.TextField()),
                ('creado', models.DateTimeField(auto_now_add=True)),
                ('atendido', models.BooleanField(default=False)),
            ],
            options={
                'ordering': ['-creado'],
            },
        ),
        migrations.CreateModel(
            name='Producto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=120)),
                ('categoria', models.CharField(choices=[('maquinas', 'Maquinas de gimnasio'), ('ropa', 'Ropa deportiva')], max_length=30)),
                ('precio', models.PositiveIntegerField()),
                ('stock', models.PositiveIntegerField(default=0)),
                ('descripcion', models.TextField(blank=True)),
                ('destacado', models.BooleanField(default=False)),
            ],
            options={
                'ordering': ['categoria', 'nombre'],
            },
        ),
        migrations.CreateModel(
            name='Pedido',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('cliente', models.CharField(max_length=120)),
                ('cantidad', models.PositiveIntegerField(default=1)),
                ('estado', models.CharField(choices=[('pendiente', 'Pendiente'), ('preparacion', 'En preparacion'), ('entregado', 'Entregado'), ('cancelado', 'Cancelado')], default='pendiente', max_length=30)),
                ('creado', models.DateTimeField(auto_now_add=True)),
                ('producto', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='myapp.producto')),
            ],
            options={
                'ordering': ['-creado'],
            },
        ),
        migrations.RunPython(cargar_productos, migrations.RunPython.noop),
    ]
