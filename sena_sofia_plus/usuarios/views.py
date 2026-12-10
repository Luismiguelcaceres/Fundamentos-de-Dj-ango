
from django.http import HttpResponse
from django.template import loader
from .models import Usuario


def saludar(request):
    template = loader.get_template('saludar.html')
    return HttpResponse(template.render({}, request))


# Vista para listar todos los usuarios de la base de datos
def listar_usuarios(request):
    template = loader.get_template('usuarios.html')
    usuarios = Usuario.objects.all().values()

    context = {
        'usuarios_html': usuarios
    }

    return HttpResponse(template.render(context, request))
