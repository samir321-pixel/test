"""
In the context of Django, a router is a component that helps in determining how
incoming HTTP requests should be routed to the appropriate view functions in your Django application.
The routing functionality provided by Django's router allows you to define the mapping between URLs
and view functions or class-based views.

To understand how routing works in Django, let's go through an explanation and an example code snippet:

Explanation:

1. URL Configuration: In Django, the routing configuration is typically defined in the project's `urls.py` file.
This file acts as the entry point for URL routing within your Django application.

2. Router Class: Django provides a `Router` class in the `rest_framework` package for handling URL routing in
Django REST Framework (DRF) applications. This router class helps in generating the necessary URL patterns for the
views associated with the different endpoints of your API.

3. Router Registration: To define the routing for your views, you need to register them with the router.
This is typically done in the `urls.py` file of your Django app. You can register the views using the router's `register()`
method, specifying the HTTP method and the associated view class or function.

4. Generated URL Patterns: Once the views are registered with the router, it automatically generates the URL patterns
for your views based on the registered routes. These URL patterns are then included in the project's `urls.py`
 file using the router's `urls` property.

"""

# myapp/urls.py

from django.urls import include, path
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'products', views.ProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
