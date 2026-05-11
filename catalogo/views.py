from django.shortcuts import render
from .models import ProductoServicio, Paquete, Partner, SolicitudCotizacion

def home(request):
    mensaje = None

    if request.method == 'POST':
        SolicitudCotizacion.objects.create(
            paquete=request.POST.get('paquete', 'No especificado'),
            nombre_empresa=request.POST.get('nombre_empresa', ''),
            contacto=request.POST.get('contacto', ''),
            correo=request.POST.get('correo', ''),
            telefono=request.POST.get('telefono', ''),
            necesidad=request.POST.get('necesidad', ''),
        )
        mensaje = 'Solicitud enviada correctamente. El equipo de Veta Datos se pondrá en contacto contigo.'

    return render(request, 'index.html', {
        'productos': ProductoServicio.objects.all().order_by('-destacado', 'tipo', 'nombre'),
        'paquetes': Paquete.objects.all(),
        'partners': Partner.objects.all(),
        'correo': 'vetadatos@hotmail.com',
        'facebook_url': 'https://www.facebook.com/profile.php?id=61589039267176',
        'instagram_url': 'https://www.instagram.com/veta.datos/',
        'mensaje': mensaje,
    })
