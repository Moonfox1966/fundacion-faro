from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("quienes-somos/", views.quienes_somos, name="quienes_somos"),
    path("programa-piloto/", views.programa_piloto, name="programa_piloto"),
    path("noticias/", views.noticias, name="noticias"),
    path("preguntas-frecuentes/", views.preguntas_frecuentes, name="preguntas_frecuentes"),
    path("contacto/", views.contacto, name="contacto"),
]