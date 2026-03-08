from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from core import models

admin.site.register(models.Season)
admin.site.register(models.Format)
admin.site.register(models.ActivityType)
admin.site.register(models.Interest)
admin.site.register(models.Tag)
admin.site.register(models.CampImage)
admin.site.register(models.CampSession)
admin.site.register(models.Review)


@admin.register(models.User)
class UserAdmin1(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "Additional Info",
            {
                "fields": (
                    "status",
                    "role",
                    "fullname",
                    "zipcode",
                    "organization",
                ),
            },
        ),
    )
    list_display = (
        "email",
        "status",
        "role",
        "fullname",
        "organization",
    )
    list_editable = ["status"]


@admin.register(models.Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ["name", "phone", "email", "created_at"]


@admin.register(models.Camp)
class CampAdmin(admin.ModelAdmin):
    fieldsets = (
        (
            "",
            {
                "fields": (
                    "creator",
                    "status",
                    "visibility",
                ),
            },
        ),
        (
            "Key Information",
            {
                "fields": (
                    "title",
                    "season",
                    "format",
                    "min_age",
                    "max_age",
                    "activity",
                    "interest",
                    "tags",
                    "start_date",
                    "end_date",
                    "cost",
                ),
            },
        ),
        (
            "Overview",
            {
                "fields": (
                    "location",
                    "description",
                ),
            },
        ),
        (
            "Details",
            {
                "fields": (
                    "policy",
                    "prerequisites",
                    "WhatToBring",
                    "Itinerary",
                    "SwimBreak",
                    "LatePickup",
                    "LunchProvided",
                ),
            },
        ),
    )
    list_display = ["creator", "status", "visibility", "created_at"]
