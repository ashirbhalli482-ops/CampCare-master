from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets

from api import filters, serializers
from core import models


class OrganizationViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.OrganizationSerializer
    http_method_names = ["get"]

    def get_queryset(self):
        queryset = models.Organization.objects.all().order_by("-id")
        return queryset


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.UserSerializer
    http_method_names = ["get"]
    filterset_class = filters.UserFilter

    def get_queryset(self):
        queryset = models.User.objects.all().order_by("-id")
        return queryset

    def get_object(self):
        models.User.objects.filter(**self.kwargs).update(organization=None)
        return super().get_object()


class CampViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.CampSerializer
    http_method_names = ["get"]
    filterset_class = filters.CampFilter

    def get_queryset(self):
        # ALL RESTRICTIONS REMOVED - returns all camps without role filtering
        queryset = models.Camp.objects.all().order_by("-id")
        return queryset


class TagViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.TagSerializer
    http_method_names = ["get"]

    def get_queryset(self):
        queryset = models.Tag.objects.all().order_by("id")
        return queryset


class SessionViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.SessionSerializer
    http_method_names = ["get"]

    def get_queryset(self):
        queryset = models.CampSession.objects.filter(camp__pk=self.kwargs['pk']).order_by("id")
        return queryset



class ReviewViewSet(viewsets.ModelViewSet):
    
    def get_serializer_class(self):
        if self.request.method == "GET":
            return serializers.ListReviewSerializer
        return serializers.ReviewSerializer
    
    
    def get_queryset(self):
        # ALL RESTRICTIONS REMOVED - returns all reviews without user filtering
        queryset = models.Review.objects.all().order_by("-id")
        if self.kwargs:
            return queryset.filter(camp=self.kwargs['pk'])
        return queryset

    def perform_create(self, serializer):
        # Note: Still saves user if authenticated, but no restriction
        user = self.request.user if hasattr(self.request.user, 'pk') and self.request.user.is_authenticated else None
        return serializer.save(camp_id=self.kwargs['pk'], user=user)