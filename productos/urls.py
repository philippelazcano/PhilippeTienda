from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("categoria/<slug:slug>/", views.por_categoria, name="por_categoria"),
    path("producto/<slug:slug>/", views.detalle, name="detalle"),
]
