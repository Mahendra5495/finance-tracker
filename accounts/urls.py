from django.urls import path
from .views import RegisterView, LoginView, Home

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("home/", Home.as_view(), name="home"),
]
