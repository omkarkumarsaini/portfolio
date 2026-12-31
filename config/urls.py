from django.contrib import admin
from django.urls import path

from main import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("file/<str:kind>/<int:pk>/", views.uploaded_file, name="uploaded_file"),
]
