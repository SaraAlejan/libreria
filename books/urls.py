from django.urls import path
from .views import book_list_create

urlpatterns = [
    path('books/', book_list_create, name='book_list_create'),
]

