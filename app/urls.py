from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_view, name='menu_page'),                         # Витрина пользователя
    path('login/', views.login_view, name='login_page'),                 # Страница входа
    path('logout/', views.logout_view, name='logout'),                   # Выход
    path('management/', views.admin_panel_view, name='admin_panel'),     # Панель CRUD
    path('add/', views.add_dish, name='add_dish'),
    path('edit/<int:dish_id>/', views.edit_dish, name='edit_dish'),
    path('delete/<int:dish_id>/', views.delete_dish, name='delete_dish'),
]
