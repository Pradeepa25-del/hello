from django.urls import path
from . import views
urlpatterns = [
    path('upload/', views.upload_photo, name='upload'),
    path('gallery/', views.gallery, name='gallery'),
]
