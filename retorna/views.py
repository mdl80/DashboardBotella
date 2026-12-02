from django.shortcuts import render

"""Esta vista se encarga de renderizar la página de inicio del sitio web."""
def home(request):
    
    return render(request, 'index.html')

