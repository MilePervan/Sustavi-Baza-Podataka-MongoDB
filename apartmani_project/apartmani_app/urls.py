from django.urls import path
from . import views

urlpatterns = [
    path('apartmana/', views.lista_apartmana, name='lista_apartmana'),
    path('apartman/update/<str:id>/', views.update_apartman, name='update_apartman'),
    path('apartman/delete/<str:id>/', views.delete_apartman, name='delete_apartman'),
    path('apartman/', views.create_apartman, name='create_apartman'),
    # other paths
]
