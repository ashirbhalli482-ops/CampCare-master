from django import forms
from django.contrib.auth import get_user_model, password_validation
from django.contrib.auth.forms import UsernameField
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from core import models


class NewUserForm(forms.ModelForm):
    error_messages = {
        "password_mismatch": _("The two password fields didn’t match."),
    }
    password = forms.CharField(
        label=_("Password"),
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        help_text=password_validation.password_validators_help_text_html(),
    )
    confirm_password = forms.CharField(
        label=_("Password confirmation"),
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        strip=False,
        help_text=_("Enter the same password as before, for verification."),
    )
    organization = forms.ModelChoiceField(
        queryset=models.Organization.objects.all(),
        label="Select an organization",
        widget=forms.Select(attrs={"class": "form-select shadow-none"}),
        empty_label="Organization not available in the list",
        required=False,
    )

    class Meta:
        model = get_user_model()
        fields = (
            "role",
            "fullname",
            "email",
            "zipcode",
            "organization",
            "password",
            "confirm_password",
        )

    def clean_confirm_password(self):
        password = self.cleaned_data.get("password")
        confirm_password = self.cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            raise ValidationError(
                self.error_messages["password_mismatch"],
                code="password_mismatch",
            )
        return confirm_password

    def _post_clean(self):
        super()._post_clean()
        password = self.cleaned_data.get("confirm_password")
        if password:
            try:
                password_validation.validate_password(password, self.instance)
            except ValidationError as error:
                self.add_error("confirm_password", error)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data["email"]
        if self.cleaned_data["role"] == models.UserTypes.PGSCA:
            user.status = models.Status.APPROVED
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class CampForm(forms.ModelForm):
    class Meta:
        model = models.Camp
        exclude = ["creator", "modified_at", "created_at"]

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request", None)
        super().__init__(*args, **kwargs)

    def create(self, **kwargs):
        instance = super().save(commit=False)
        instance.creator = self.request.user
        instance.save()
        tag_names = self.request.POST.getlist("tags")
        if tag_names:
            tags = models.Tag.objects.filter(pk__in=tag_names)
            instance.save()
            instance.tags.set(tags)
        images = self.files.getlist("image")
        for image in images:
            models.CampImage.objects.create(camp=instance, image=image)
        return instance


class CampSessionForm(forms.ModelForm):
    class Meta:
        model = models.CampSession
        exclude = ["modified_at", "created_at"]


class ContactUsForm(forms.ModelForm):
    class Meta:
        model = models.ContactUs
        exclude = ["modified_at", "created_at"]
