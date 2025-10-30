from django.contrib import admin
from .models import Estudiante, Pais

# Personalización del panel de administración
admin.site.site_header = "Sistema de Gestión de Estudiantes"
admin.site.site_title = "Panel de Administración"
admin.site.index_title = "Bienvenido al Sistema"

# Modelo País
@admin.register(Pais)
class PaisAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')  # Muestra también el ID
    search_fields = ('nombre',)
    ordering = ('nombre',)

# Modelo Estudiante
@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nombre',
        'email',
        'direccion',
        'pais',
        'fecha_registro',
        'fecha_modificacion',
    )
    search_fields = ('nombre', 'email', 'direccion')
    list_filter = ('pais',)
    ordering = ('nombre',)
    readonly_fields = ('fecha_registro', 'fecha_modificacion')



