from django.urls import path

from . import views


urlpatterns = [    
    path('', views.Intro.as_view(), name='intro'),
    path('lab/', views.IndexView.as_view(), name='home'),
    path('equipment/', views.EquipmentView.as_view(), name='eq'),
    path('contacts/', views.Contacts.as_view(), name='contacts'),
    path('demo/', views.demo_access_view, name='demo_access'),
    path('demo-register/', views.demo_exit_to_register, name='demo_exit_to_register'),

      ]

