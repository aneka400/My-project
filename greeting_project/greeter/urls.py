from django.urls import path
from . import views

app_name = 'greeter'

urlpatterns = [
    path('', views.index, name='index'),
]
