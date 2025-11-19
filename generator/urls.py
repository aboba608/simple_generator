from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('qr/', views.qr_page, name='qr'),
    path('barcode/', views.barcode_page, name='barcode'),
]
