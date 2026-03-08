import django_filters
from django.db.models import Count, Q
from django.forms.widgets import TextInput
from django_filters import rest_framework as filters

from core import models


def placeholder(text):
    return TextInput(attrs={"placeholder": text})


class UserFilter(django_filters.FilterSet):
    status = django_filters.ChoiceFilter(
        choices=models.Status.choices,
    )
    name = django_filters.CharFilter(
        label="User Name",
        method="filter_by_name",
        widget=placeholder("Name"),
    )

    def filter_by_name(self, queryset, name, value):
        queryset = models.User.objects.filter(Q(fullname__icontains=value)|Q(email__icontains=value)|Q(zipcode__icontains=value))
        return queryset

    class Meta:
        model = models.User
        fields = ["status"]


class CampFilter(filters.FilterSet):
    status = django_filters.CharFilter(
        label="Camp Status",
        method="filter_by_status",
        widget=placeholder("Status"),
    )
    camp = django_filters.CharFilter(
        label="Camp",
        method="filter_by_camp",
        widget=placeholder("Camp Name"),
    )
    created_at = django_filters.CharFilter(
        field_name="created_at",
        lookup_expr="date",
    )

    def filter_by_status(self, queryset, name, value):
        if value == "HID":
            return queryset.filter(visibility=False)
        else:
            return queryset.filter(status=value)

    def filter_by_camp(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
            | Q(season__name__icontains=value)
            | Q(tags__name__icontains=value)
            | Q(interest__name__icontains=value)
            | Q(format__name__icontains=value)
            | Q(activity__name__icontains=value)
            | Q(creator__organization__name__icontains=value),
        ).distinct()


    class Meta:
        model = models.Camp
        fields = ["status", "camp", "season", "tags", "interest", "created_at", "activity"]
