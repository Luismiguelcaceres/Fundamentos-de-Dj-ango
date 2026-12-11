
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

    context = {    #puente entre la vista y la plantilla
        'usuarios_html': usuarios
    }

    return HttpResponse(template.render(context, request))
    
    
# mostrar la infromacion del usuario en detalle 
def detalle_usuario(request, usuario_id):
    template = loader.get_template('detalle_usuario.html')
    usuario = Usuario.objects.get(id=usuario_id)

    context = {
        'usuario_html': usuario
    }

    return HttpResponse(template.render(context, request))    



