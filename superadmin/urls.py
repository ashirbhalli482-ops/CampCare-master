from django.urls import path

from superadmin import views
app_name = 'superadmin'
urlpatterns = [
    path("", views.index.as_view(), name="superadmin-index"),
    path("index/", views.index.as_view(), name="superadmin-index"),
    path(
        "approve-user-linkage/",
        views.ApproveUserLinkage.as_view(),
        name="approve-user-linkage",
    ),
    path("approve-camps/", views.ApproveCamps.as_view(), name="approve-camps"),
    path("camps/<str:method>", views.Camps.as_view(), name="camps"),
    path("user/", views.User.as_view(), name="user"),
    path(
        "organizations/<str:method>/",
        views.Organization.as_view(),
        name="organizations",
    ),
    path("CampDetail/<int:id>/", views.CampDetail.as_view(), name="CampDetail"),
    path("Camp/<int:id>/", views.Camp.as_view(), name="Camp"),
    path("Session/<int:id>/", views.Session.as_view(), name="Session"),
    # path(
    #     "current-session-active/",
    #     views.CurrentSessionActive.as_view(),
    #     name="current-session-active",
    # ),
    path(
        "camp-current-season-hidden/",
        views.CampCurrentSeasonHidden.as_view(),
        name="camp-current-season-hidden",
    ),
    path("camp-past-season/", views.CampPastSeason.as_view(), name="camp-past-season"),
    path("tags/", views.Tags.as_view(), name="tags"),
    path("review/", views.Review.as_view(), name="review"),
    path(
        "WebsiteAnalytics/",
        views.WebsiteAnalytics.as_view(),
        name="WebsiteAnalytics",
    ),
]
