from django.urls import path
from . import views

urlpatterns =[
    path('hello/', views.shop_view, name='shop_hello')
]