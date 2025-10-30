from django.http import HttpResponse

# Debe recibir el parámetro request
def inicio(request):
    return HttpResponse("<h1 style='color:blue; text-align:center;'>Bienvenido al Sistema de Estudiantes</h1>")



