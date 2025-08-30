# api/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# If you're using ViewSets with a router
router = DefaultRouter()

urlpatterns = [
    # Include router URLs if you have any
    # Or define individual URL patterns
    # Or define individual URL patterns

    path('test/', views.test_api, name='test-api'),
    path('echo/', views.echo_api, name='echo-api'),
    path('hello/', views.hello, name='hello-api'),

]