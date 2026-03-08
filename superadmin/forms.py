from django import forms

from core import models


class OrganizationForm(forms.ModelForm):
    class Meta:
        model = models.Organization
        exclude = ("modified_at", "created_at")
