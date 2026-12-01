from django.urls import path
from . import views

urlpatterns = [
    path('parser/', views.ReadListView.as_view(), name='read_list'),
    path('parser/form/', views.ReadFormView.as_view(), name='read_form'),
]
