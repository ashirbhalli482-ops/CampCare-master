from django.shortcuts import redirect
from django.urls import resolve, reverse
from django.urls.exceptions import Resolver404
from core import models
from project import settings
from django.contrib import messages
from django.contrib.staticfiles.views import serve

def subscription_check(user):
    # Note: This function is not currently used but kept for potential future use
    # WebModels reference removed as it's not defined
    return False

class LoginRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # ALL RESTRICTIONS REMOVED - Middleware now allows all access
        if request.path.startswith(settings.STATIC_URL):
            return serve(request, request.path[len(settings.STATIC_URL):])
        
        # Allow all requests to pass through without authentication or role checks
        return self.get_response(request)