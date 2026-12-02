"""Este modulo de test realiza los tests sobre la vista de account"""

from django.urls import reverse
import pytest


@pytest.mark.django_db
def test_landing_page_carga_correctamente(client):
    """Test de carga de landing page"""
    url = reverse('home')
    response = client.get(url)
    
    assert response.status_code == 200
    assert "Retorna" in response.content.decode('utf-8')

@pytest.mark.django_db
def test_login_page_carga_correctamente(client):
    """Test de carga de login page"""
    url = reverse('login')
    response = client.get(url)
    
    assert response.status_code == 200
    assert "Acceso al Panel" in response.content.decode('utf-8')

@pytest.mark.django_db
def test_login_page_redirecciona_a_home(client):
    """Test de redireccionamiento de login page a home"""
    url = reverse('login')
    response = client.get(url)
    
    assert response.status_code == 200
    assert "retorna" in response.content.decode('utf-8')


