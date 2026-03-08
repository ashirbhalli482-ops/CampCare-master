from django.urls import path

from core import views
app_name = 'core'
urlpatterns = [
    path("RedirectLogin/", views.RedirectLogin.as_view(), name="RedirectLogin"),
    path("signup/", views.signup.as_view(), name="signup"),
    path("", views.index.as_view(), name="home"),
    path("index/", views.index.as_view(), name="index"),
    path("camps/", views.Camps.as_view(), name="camps"),
    path("camp-detail/<int:id>/", views.CampDetail.as_view(), name="camp-detail"),
    path("ContactUs/", views.ContactUs.as_view(), name="ContactUs"),
    path("FAQs/", views.FAQs.as_view(), name="FAQs"),
    path(
        r"^activate/(?P<uidb64>[0-9A-Za-z_\-]+)/(?P<token>[0-9A-Za-z]{1,13}-[0-9A-Za-z]{1,20})/$",
        views.activate,
        name="activate",
    ),
]
