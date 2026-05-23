from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.shortcuts import redirect, render
from .forms import ContactoForm, PedidoForm
from .models import MensajeContacto, Pedido, Producto


PRODUCTOS_INICIALES = [
    ('Prensa de piernas', 'maquinas', 2500000, 6, 'Equipo de fuerza para entrenamiento de tren inferior.', True),
    ('Maquina de remo', 'maquinas', 2740000, 4, 'Cardio y espalda en un equipo compacto para gimnasio.', True),
    ('Caminadora electrica', 'maquinas', 2290000, 5, 'Equipo cardiovascular con control de velocidad e inclinacion.', False),
    ('Bicicleta estatica', 'maquinas', 2500000, 8, 'Bicicleta para rutinas de resistencia de bajo impacto.', False),
    ('Jaula de potencia', 'maquinas', 2500000, 3, 'Estacion robusta para sentadilla, press y peso libre.', True),
    ('Camisa oversize deportiva', 'ropa', 80000, 30, 'Prenda comoda para entrenamiento y uso casual.', True),
    ('Jogger cargo', 'ropa', 120000, 24, 'Pantalon deportivo con bolsillos funcionales.', True),
    ('Set de entrenamiento', 'ropa', 150000, 18, 'Conjunto ligero para rutinas de alta movilidad.', False),
]


def asegurar_catalogo():
    if Producto.objects.exists():
        return

    Producto.objects.bulk_create([
        Producto(
            nombre=nombre,
            categoria=categoria,
            precio=precio,
            stock=stock,
            descripcion=descripcion,
            destacado=destacado,
        )
        for nombre, categoria, precio, stock, descripcion, destacado in PRODUCTOS_INICIALES
    ])

def index(request):
    asegurar_catalogo()
    categoria = request.GET.get('categoria', 'todas')
    productos = Producto.objects.all()
    if categoria in dict(Producto.CATEGORIAS):
        productos = productos.filter(categoria=categoria)

    contexto = {
        'productos': productos,
        'categoria_actual': categoria,
        'total_productos': Producto.objects.count(),
        'destacados': Producto.objects.filter(destacado=True)[:3],
    }
    return render(request, 'myapp/index.html', contexto)

def contacto(request):
    form = ContactoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Tu mensaje fue recibido. El equipo lo revisara pronto.')
        return redirect('contacto')
    return render(request, 'myapp/contacto.html', {'form': form})

@login_required
def dashboard(request):
    asegurar_catalogo()
    total_inventario = Producto.objects.aggregate(total=Sum('stock'))['total'] or 0
    pedidos_por_estado = Pedido.objects.values('estado').annotate(total=Count('id'))
    contexto = {
        'total_productos': Producto.objects.count(),
        'total_inventario': total_inventario,
        'total_pedidos': Pedido.objects.count(),
        'mensajes_pendientes': MensajeContacto.objects.filter(atendido=False).count(),
        'pedidos_recientes': Pedido.objects.select_related('producto')[:5],
        'pedidos_por_estado': list(pedidos_por_estado),
    }
    return render(request, 'myapp/dashboard.html', contexto)


@login_required
def pedidos(request):
    asegurar_catalogo()
    form = PedidoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Pedido registrado correctamente.')
        return redirect('pedidos')

    contexto = {
        'form': form,
        'pedidos': Pedido.objects.select_related('producto')[:20],
    }
    return render(request, 'myapp/pedidos.html', contexto)



