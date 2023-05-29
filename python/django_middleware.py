"""
In Django, middleware is a component that sits between the web server and the view functions or class-based views,
allowing you to process requests and responses globally before they reach the view layer.
Middleware provides a way to add extra functionality to the request/response handling process in Django.

Here's an explanation and an example code snippet to understand middleware in Django:

Explanation:

Middleware Process: When a request is received by Django, it passes through a series of middleware components
before reaching the view. Each middleware component can inspect and modify the request and perform additional processing.
Similarly, after the view has generated a response, the response passes back through the middleware components,
allowing them to modify or process the response before it is sent back to the client.

Global Scope: Middleware operates globally, meaning it affects all requests and responses passing through the
Django application. This allows you to implement functionalities such as authentication, logging, error handling,
request/response manipulation, and more at a central location.

Ordering: The order in which middleware components are listed in the MIDDLEWARE setting in your Django project's settings.py
file matters. The request passes through each middleware component in the order they are defined, and the response
passes through them in reverse order.
"""

# myapp/middleware.py

class CustomHeaderMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Code to execute before the view is called
        response = self.get_response(request)
        # Code to execute after the view has returned a response

        # Add a custom header to the response
        response['X-Custom-Header'] = 'Hello from CustomHeaderMiddleware'
        return response
