from django.urls import path
from . import views

urlpatterns = [
    path('', views.image_upload_view, name='upload'),  # 👈 add name='upload'
    path('result/', views.result_view, name='result'),
]
