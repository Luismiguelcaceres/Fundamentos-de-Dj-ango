from django.http import HttpResponse
from django.template import loader
from .models import Aprendiz


# Vista para listar todos los aprendices de la base de datos
def listar_aprendices(request):
    template = loader.get_template('aprendices.html')
    aprendices = Aprendiz.objects.all().values()

    context = {  # puente entre la vista y la plantilla
        'aprendices_html': aprendices,
        'total_aprendices': aprendices.count(),
    }

    return HttpResponse(template.render(context, request))


# Vista para mostrar el detalle de un aprendiz
def detalle_aprendiz(request, aprendiz_id):
    template = loader.get_template('detalle_aprendiz.html')
    aprendiz = Aprendiz.objects.get(id=aprendiz_id)
    context = {
        'aprendiz_html': aprendiz
    }

    return HttpResponse(template.render(context, request))