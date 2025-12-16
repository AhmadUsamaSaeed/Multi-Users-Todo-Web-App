from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('home/', views.home, name='home'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('logout/', views.logout, name='logout'),
    path('update/<int:id>/', views.update, name='update'),
    
]