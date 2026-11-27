from django.urls import path

from . import views

app_name = 'store'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('', views.product_list, name='product_list'),
]
