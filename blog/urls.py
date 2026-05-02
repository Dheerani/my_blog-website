from django.urls import path
from . import views

urlpatterns = [
    # path('', views.index, name='index'),
    path('', views.home, name='home'),
    # path('base/', views.base_page, name='base'),   
    path('home/', views.home, name='home'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('posts/', views.post_list, name='post_list'),

    path('add/', views.add_post, name='add_post'),

    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),

    path('profile/', views.user_profile, name='user_profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),

    path('edit/<int:id>/', views.edit_post, name='edit_post'),
    path('delete/<int:id>/', views.delete_post, name='delete_post'),
]