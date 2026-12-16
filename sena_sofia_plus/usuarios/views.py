from tempfile import template
from django.http import HttpResponse, request
from django.shortcuts import render
from django.template import context, loader

from .models import Usuario

# Nuevas importaciones para las vistas basadas en clases (CBV)
from .forms import UsuarioForm
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import (
    TemplateView,
    ListView,
    CreateView,
    DetailView,
    UpdateView,
    DeleteView,
)

def saludar(request):
    template = loader.get_template('saludar.html')
    return HttpResponse(template.render({}, request))


# Vista para listar todos los usuarios de la base de datos 
def listar_usuarios(request):
    template = loader.get_template('usuarios.html')
    usuarios = Usuario.objects.all().values()

    context = {  # puente entre la vista y la plantilla
        'usuarios_html': usuarios
    }

    return HttpResponse(template.render(context, request))


# Mostrar la información del usuario en detalle
def detalle_usuario(request, usuario_id):
    template = loader.get_template('detalle_usuario.html')
    usuario = Usuario.objects.get(id=usuario_id)

    context = {
        'usuario_html': usuario
    }

    return HttpResponse(template.render(context, request))


# Vista del Panel Principal
class DashboardView(TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Panel de Control'
        context['total_usuarios'] = Usuario.objects.count()
        context['usuarios_activos'] = Usuario.objects.filter(estado=True).count()
        context['usuarios_inactivos'] = Usuario.objects.filter(estado=False).count()
        context['usuarios_recientes'] = Usuario.objects.all().order_by('-id')[:5]
        context['usuarios'] = Usuario.objects.all()
        return context
    
    class UsuarioListView(ListView):
        model = Usuario
        template_name = 'listar_usuarios.html'
        context_object_name = 'usuarios_html'
        ordering = ['id']
        
        
        class usuarioCreateView(SuccessMessageMixin, CreateView):
            model = Usuario
            template_name = 'form_usuario.html'
            form_class = UsuarioForm
            success_url = reverse_lazy('lista_usuarios')
            success_message = 'el usuario %(nombre)s fue registrado exitosamente.'
        
            def get_context_data(self, **kwargs):
                context = super().get_context_data(**kwargs)
                context['titulo'] = 'Registrar Usuario'
                context['accion'] = 'crear'
                return context
            
            def form_valid(self, form):
                messages.error(self.request,'no se puede registrar el usuario. revisa los errores en el formulario.')
                return super().form_invalid(form)   
            
            class UsuarioDetailView(DetailView):
                model = Usuario
                template_name = 'detalle_usuario.html'
                context_object_name = 'usuario_html'
                pk_url_kwarg = 'usuario_id'
                
                class UsuarioDeleteView(DeleteView):
                    model = Usuario
                    pk_url_kwarg = 'usuario_id'
                    success_url = reverse_lazy('lista_usuarios')
                    
                    def form_valid(self, form):
                        usuario = self.get_object()
                        messages.success(self.request, f'El usuario {usuario.nombre} ha sido eliminado exitosamente.')
                        return super().form_valid(form)