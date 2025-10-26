from django.urls import path
from . import views

urlpatterns =[
    path('hello/', views.blog_view, name='blog_hello')
] 