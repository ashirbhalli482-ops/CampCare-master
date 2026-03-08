from django.utils import timesince, timezone
from rest_framework import serializers

from core import models
from project import settings


def BuildTime(created_at):
    today = timezone.now().date()
    if today == created_at.date():
        date = created_at.time().strftime("%I:%M %p")
    else:
        date = f"{created_at.date()} {created_at.time().strftime('%I:%M %p')}"
    return date


class OrganizationSerializer(serializers.ModelSerializer):
    preferred = serializers.SerializerMethodField()

    def get_preferred(self, instance):
        url = f"{settings.STATIC_URL}superadmin/img/bage_img.png"
        return url if instance.preferred else ""

    class Meta:
        model = models.Organization
        fields = "__all__"


class UserSerializer(serializers.ModelSerializer):
    role = serializers.CharField(source="get_role_display")
    organization = OrganizationSerializer()

    class Meta:
        model = models.User
        fields = "__all__"


class CampImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CampImage
        exclude = ("camp", "modified_at", "created_at")


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Tag
        fields = "__all__"


class CampSerializer(serializers.ModelSerializer):
    creator = UserSerializer()
    status = serializers.CharField(source="get_status_display")
    season = serializers.CharField(source="season.name")
    format = serializers.CharField(source="format.name")
    interest = serializers.CharField(source="interest.name")
    activity = serializers.CharField(source="activity.name")
    image = serializers.URLField(source="creator.organization.logo.url", required=False)
    preferred = serializers.BooleanField(
        source="creator.organization.preferred",
        required=False,
    )
    tags = TagSerializer(many=True)

    class Meta:
        model = models.Camp
        fields = [
            "id",
            "creator",
            "status",
            "title",
            "season",
            "format",
            "location",
            "description",
            "image",
            "tags",
            "visibility",
            "interest",
            "activity",
            "preferred",
        ]


class SessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CampSession
        exclude = ("modified_at","created_at")


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Review
        exclude = ("created_at","camp","user")


class ListReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    camp = serializers.CharField(source="camp.title")
    class Meta:
        model = models.Review
        exclude = ("created_at",)
