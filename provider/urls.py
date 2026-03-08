from django.urls import path

from provider import views
app_name = 'provider'
urlpatterns = [
    path("", views.Dashboard.as_view(), name="Dashboard"),
    path("Dashboard/", views.Dashboard.as_view(), name="Dashboard"),
    path("Camp/", views.Camp.as_view(), name="Camp"),
    path("Camp/<int:id>/", views.Camp.as_view(), name="Camp"),
    path("MyCamp/", views.MyCamp.as_view(), name="MyCamp"),
    # path("MyOrgnaization/", views.MyOrgnaization.as_view(), name="MyOrgnaization"),
    path("Session/<int:id>/", views.Session.as_view(), name="Session"),
    path("CampDetail/<int:id>/", views.CampDetail.as_view(), name="CampDetail"),
    path(
        "OrganizationDetail/",
        views.OrganizationDetail.as_view(),
        name="OrganizationDetail",
    ),
    path(
        "AddSessionFrom/<int:camp>/",
        views.AddSessionFrom.as_view(),
        name="AddSessionFrom",
    ),
    path(
        "AddSessionFrom/<int:camp>/<int:session>/",
        views.AddSessionFrom.as_view(),
        name="AddSessionFrom",
    ),
]
