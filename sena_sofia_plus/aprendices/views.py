from django.http import HttpResponse
from django.template import loader



# Vista para listar todos los usuarios de la base de datos
def listar_aprendices(request):
    template = loader.get_template('aprendices.html')
    aprendices = Aprendiz.objects.all().values()

    context = {    #puente entre la vista y la plantilla
        'aprendices_html': aprendices
    }

    return HttpResponse(template.render(context, request))