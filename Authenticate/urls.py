from django.urls import path
from . import views
urlpatterns = [
    path('register',views.register_view,name="register"),
    path('home',views.Home,name="home"),
    path('login',views.Login,name="login")
]
