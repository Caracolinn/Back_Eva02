from django.urls import path
from . import views

urlpatterns = [
    path('', views.saludar, name="home"),  # <-- cambia aquí
    path('detalle/<int:id>/', views.detalle, name='detalle'),
    path('categoria/<str:categoria>/', views.categoria, name="categoria"),
]
