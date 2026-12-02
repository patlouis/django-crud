from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_view, name='create_view'),
    path('create_employee/', views.create_employee, name='create_employee'),
    path('update/<int:id>/', views.update_view, name='update_view'),
    path('update_employee/<int:id>/', views.update_employee, name='update_employee'),
    path('delete_employee/<int:id>/', views.delete_employee, name='delete_employee'),
]