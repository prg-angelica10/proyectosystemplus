from django.urls import path
from . import views


app_name = 'productos'

urlpatterns = [
    path('', views.lista, name='lista'),
    path('nuevo/', views.crear, name='crear'),
    path('<str:codigoentrada>/', views.detalle, name='detalle'),
    path('<str:codigoentrada>/editar/', views.editar, name='editar'),

    #categorias

    path('Categorias', views.listacategorias, name='listacategorias'),
    path('Categorias/nuevo/', views.crearCategoria, name='crearCategoria'),
    path('Categorias/<int:pk>/', views.detalleCategoria, name='detalleCategoria'),
    path('Categorias<int:pk>/editar/', views.editarCategoria, name='editarCategoria'),
    

]