from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('product/', views.MainPageView.as_view(), name='index.html' ),
]
