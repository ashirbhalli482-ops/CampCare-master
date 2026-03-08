from django.urls import include, path
from rest_framework import routers

from api import views
app_name = "api"
router = routers.DefaultRouter()
router.register(r"Organizations", views.OrganizationViewSet, "Organizations")
router.register(r"Users", views.UserViewSet, "Users")
router.register(r"Camps", views.CampViewSet, "Camps")
router.register(r"Tags", views.TagViewSet, "Tags")


urlpatterns = [
    path("Session/<int:pk>/",views.SessionViewSet.as_view({"get":"list"}),name="SessionV"),
    path("Review/<int:pk>/",views.ReviewViewSet.as_view({"get":"list","post":"create"}),name="Review"),
    path("Review/",views.ReviewViewSet.as_view({"get":"list"}),name="Review"),
    path("", include(router.urls)),
]
