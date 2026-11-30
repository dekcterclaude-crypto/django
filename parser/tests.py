from django.urls import path
from . import views

urlpatterns = [
    path('read_book_list/', views.ReadListView.as_view(), name='read'),
    path('form_parser/', views.ReadFormView.as_view(), name='form_read'),
]