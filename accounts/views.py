from django.shortcuts import render

from accounts.models import UserRetorna

"""Esta vista se encarga de devolver la pagina de login y manejar la logica de las cuentas de usuario."""
# Create your views here.

def login(request):
    return render(request, 'accounts/login.html')


"""Funcion para crear un ususario de tipo UserRetorna"""
def crearUsuarioRetorna( email, razonsocial, cuit,password):
    user = UserRetorna.objects.create_user(email=email, razonsocial=razonsocial, cuit=cuit, password=password)
    return user
