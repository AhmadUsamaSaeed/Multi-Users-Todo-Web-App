from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='signup'),        # Signup page
    path('login/', views.login_view, name='login'),  # Login page
    path('home/', views.home, name='home'),     # Home page
    path('delete/<int:id>/', views.delete_task, name='delete_task'),
    path('logout/', views.logout_view, name='logout'),
    path('update/<int:id>/', views.update_task, name='update_task'),

]
