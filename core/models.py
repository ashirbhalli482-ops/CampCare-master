from django.contrib.auth.models import AbstractUser
from django.db import models
from django.urls import reverse
from django.utils.translation import gettext as _


class Status(models.TextChoices):
    SUBMITTED = "SUB", "Submitted, Awaiting Approval"
    APPROVED = "APP", "Approved"
    REJECTED = "REJ", "Rejected"


class UserTypes(models.TextChoices):
    ADMIN = "ADM", "Super Admin"
    PGSCA = "PGS", "Parent/Guardian searching for Camps/Aftercare"
    CAP = "CAP", "Camp/Aftercare Provider"


class Organization(models.Model):
    name = models.CharField(_("Organization Name"), max_length=50)
    abbreviation = models.CharField(_("Organization Abbreviation"), max_length=50)
    logo = models.ImageField(_("Logo"), upload_to="Logos/")
    phone = models.CharField(_("Phone"), max_length=17)
    website = models.URLField(_("Website"), max_length=200)
    email = models.EmailField(_("Email"), max_length=254)
    address = models.CharField(_("Organization Address"), max_length=50)
    preferred = models.BooleanField(_("Preferred Partner"), default=False)
    about = models.TextField(_("About Organization"))
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    status = models.CharField(
        _("Status"),
        max_length=3,
        choices=Status.choices,
        default=Status.SUBMITTED,
    )
    role = models.CharField(_("Account Type"), max_length=3, choices=UserTypes.choices)
    fullname = models.CharField(_("Full Name"), max_length=50)
    email = models.EmailField(_("Email"), unique=True, null=False)
    zipcode = models.CharField(_("Zip Code"), max_length=5)
    organization = models.ForeignKey(
        Organization,
        verbose_name=_("Organization"),
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email


class Season(models.Model):
    name = models.CharField(_("Season Name"), max_length=50)
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.name


class Format(models.Model):
    name = models.CharField(_("Format Name"), max_length=50)
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.name


class ActivityType(models.Model):
    name = models.CharField(_("Activity Title"), max_length=50)
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.name


class Interest(models.Model):
    name = models.CharField(_("Interest Title"), max_length=50)
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    class Meta:
        verbose_name = _("Area of Interest")
        verbose_name_plural = _("Area of Interests")

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(_("Tag Title"), max_length=50)
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.name


class CampStatus(models.TextChoices):
    SAVED = "SAV", "Draft Saved"
    SUBMITTED = "SUB", "Submitted, Awaiting Approval"
    APPROVED = Status.APPROVED
    REJECTED = Status.REJECTED
    PAST = "PAS", "Approved, Past"


class Camp(models.Model):
    creator = models.ForeignKey(
        User,
        verbose_name=_("Creator"),
        on_delete=models.PROTECT,
    )
    status = models.CharField(
        _("Status"),
        max_length=3,
        choices=CampStatus.choices,
        default=CampStatus.SUBMITTED,
    )
    visibility = models.BooleanField(_("Visible"))
    # Key Information
    title = models.CharField(_("Camp Title"), max_length=50)
    season = models.ForeignKey(
        Season,
        verbose_name=_("Season"),
        on_delete=models.PROTECT,
    )
    format = models.ForeignKey(
        Format,
        verbose_name=_("Format"),
        on_delete=models.PROTECT,
    )
    min_age = models.PositiveIntegerField(_("Min age"))
    max_age = models.PositiveIntegerField(_("Max age"))
    activity = models.ForeignKey(
        ActivityType,
        verbose_name=_("Activity Type"),
        on_delete=models.PROTECT,
    )
    interest = models.ForeignKey(
        Interest,
        verbose_name=_("Area of interest"),
        on_delete=models.PROTECT,
    )
    tags = models.ManyToManyField(Tag, verbose_name=_("Tags"))
    start_date = models.DateField(_("Start Date"))
    end_date = models.DateField(_("End Date"))
    cost = models.PositiveIntegerField(_("Cost"))
    # Overview
    location = models.CharField(_("Location"), max_length=800)
    description = models.TextField(_("Description"))
    # Details
    policy = models.TextField(_("Cancellation Policy"))
    prerequisites = models.TextField(_("Prerequisites"))
    WhatToBring = models.TextField(_("What to Bring"))
    Itinerary = models.TextField(_("Itinerary"))
    SwimBreak = models.BooleanField(_("Swin Break"))
    LatePickup = models.BooleanField(_("Late Pickup"))
    LunchProvided = models.BooleanField(_("Lunch Provided by Camp"))
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.title


class CampImage(models.Model):
    camp = models.ForeignKey(
        Camp,
        verbose_name=_("Camp"),
        on_delete=models.CASCADE,
        related_name="campimage",
    )
    image = models.ImageField(_("Image"), upload_to="CampImages/")
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.camp.title


class CampSession(models.Model):
    camp = models.ForeignKey(Camp, verbose_name=_("Camp"), on_delete=models.CASCADE)
    location = models.TextField(_("Location"))
    availability = models.BooleanField(_("Spots Available"), default=True)
    theme = models.CharField(_("Theme"), max_length=50)
    start_date = models.DateField(_("Start Date"))
    end_date = models.DateField(_("End Date"))
    image = models.ImageField(_("Image"), upload_to="CampSessionImages/")
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    def __str__(self):
        return self.camp.title


class ContactUs(models.Model):
    name = models.CharField(_("Name"), max_length=50)
    email = models.EmailField(_("Email"), max_length=50)
    subject = models.CharField(_("Subject"), max_length=50)
    message = models.CharField(_("Message"), max_length=1500)
    modified_at = models.DateTimeField(_("Modified at"), auto_now=True)
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)


class Review(models.Model):
    user = models.ForeignKey(
        User,
        verbose_name=_("user"),
        on_delete=models.PROTECT,
    )
    camp = models.ForeignKey(
        Camp,
        verbose_name=_("Camp"),
        on_delete=models.PROTECT,
    )
    name = models.CharField(_("Name"), max_length=50)
    rating = models.PositiveIntegerField(_("Rating"))
    message = models.TextField(_("Message"))
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)


