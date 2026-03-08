from http import HTTPStatus

from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.decorators import method_decorator
from django.views import View
from django.views.generic import TemplateView
from project.settings import LOGIN_URL
from api import serializers
from core import models,forms as corefrom
from superadmin import forms


class index(TemplateView):
    template_name = "superadmin/index.html"
    context = {}
    def get(self,request):
        context = self.context 
        context['camp'] = models.Camp.objects.filter(status=models.CampStatus.SUBMITTED).count()
        context['org'] = models.Organization.objects.all().count()
        context['user'] = models.User.objects.filter(status=models.Status.SUBMITTED).count()
        return render(request, self.template_name, context=self.context)

class ApproveUserLinkage(TemplateView):
    template_name = "superadmin/approve-user-linkage.html"

    def post(self, request, *args, **kwargs):
        models.User.objects.filter(pk=request.POST["id"]).update(
            status=request.POST["status"],
        )
        return HttpResponse(status=200)

class ApproveCamps(TemplateView):
    template_name = "superadmin/approve-camps.html"

    def post(self, request, *args, **kwargs):
        for i in models.CampStatus.choices:
            print(i)
        models.Camp.objects.filter(pk=request.POST["id"]).update(
            status=request.POST["status"],
        )
        return HttpResponse(status=200)

class Camps(TemplateView):
    template_name = "superadmin/camp-details.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.kwargs["method"] == "list":
            self.template_name = "superadmin/camps.html"
            context["status"] = models.CampStatus.choices
        elif self.kwargs["method"] == "details":
            self.template_name = "superadmin/camp-details.html"
            context["camp"] = get_object_or_404(models.Camp, id=self.request.GET["id"])
        return context

class User(TemplateView):
    template_name = "superadmin/user.html"

class Organization(TemplateView):
    template_name = "superadmin/organization.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.kwargs["method"] == "list":
            self.template_name = "superadmin/organization.html"

        elif self.kwargs["method"] == "create":
            self.template_name = "superadmin/create-organization.html"
            context["form"] = forms.OrganizationForm()
            
        elif self.kwargs["method"] == "details":
            self.template_name = "superadmin/organization-detail.html"
            org = get_object_or_404(models.Organization, id=self.request.GET["id"])
            context["org"] = org
            context["camps"] = models.Camp.objects.filter(
                creator__organization=org,
            ).count()
            context["sessions"] = models.CampSession.objects.filter(
                camp__creator__organization=org,
            ).count()
            context["users"] = models.User.objects.filter(organization=org)
        return context

    def post(self, request, *args, **kwargs):
        form = forms.OrganizationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            print("Organization created successfully")
            return redirect("organizations", method="list")
        context = self.get_context_data()
        context["form"] = form
        return render(request, self.get_template_names()[0], context)

class CampCurrentSeasonHidden(TemplateView):
    template_name = "superadmin/camp-current-season-hidden.html"



class CampPastSeason(TemplateView):
    template_name = "superadmin/camp-past-season.html"



class Tags(TemplateView):
    template_name = "superadmin/tags.html"

    def post(self, request):
        if 'id' in request.POST:
            models.Tag.objects.filter(pk=request.POST["id"]).update(
                name=request.POST["name"],
            )
            return HttpResponse(status=201)
        obj, created = models.Tag.objects.get_or_create(name=request.POST["name"])
        if created:
            return JsonResponse(
                serializers.TagSerializer(obj).data,
                status=HTTPStatus.CREATED,
            )
        return JsonResponse({}, status=HTTPStatus.FOUND)

class Review(TemplateView):
    template_name = "superadmin/review.html"


class WebsiteAnalytics(TemplateView):
    template_name = "superadmin/Website_Analytics.html"



class CampDetail(View):
    template_name = "superadmin\camp-details.html"
    context = {}

    def get(self, request, *args, **kwargs):
        context = self.context
        context["camp"] = models.Camp.objects.get(pk=kwargs["id"])
        context["campimg"] = models.CampImage.objects.filter(
            camp__creator=request.user,
            camp__pk=kwargs["id"],
        )
        return render(
            request=request,
            template_name=self.template_name,
            context=self.context,
        )



class Camp(View):
    template_name = "superadmin\create_new_camp_sidebar.html"

    def get_context_data(self, **kwargs):
        context = {}
        context["Season"] = models.Season.objects.all()
        context["format"] = models.Format.objects.all()
        context["ativity"] = models.ActivityType.objects.all()
        context["interest"] = models.Interest.objects.all()
        context["tag"] = models.Tag.objects.all()
        context["form"] = corefrom.CampForm()
        return context

    def get(self, request, *args, **kwargs):
        context = self.get_context_data()
        if "id" in kwargs:
            context["camp"] = models.Camp.objects.get(
                pk=kwargs["id"],
            )
            return render(
                request=request,
                template_name="superadmin\create_new_camp_sidebar_edit.html",
                context=context,
            )
        return render(
            request=request,
            template_name=self.template_name,
            context=context,
        )

    def post(self, request, *args, **kwargs):
        if "id" in kwargs:
            obj = models.Camp.objects.get(pk=kwargs["id"])
            data = request.POST.copy()
            for key in data:
                if data[key] and not key in ["csrfmiddlewaretoken", "tags"]:
                    if isinstance(
                        models.Camp._meta.get_field(key),
                        models.models.ForeignKey,
                    ):
                        setattr(obj, f"{key}_id", data[key])
                    else:
                        setattr(obj, key, data[key])

            tag_names = request.POST.getlist("tags")
            if tag_names:
                tags = models.Tag.objects.filter(pk__in=tag_names)
                obj.tags.set(tags)
            images = request.FILES.getlist("image")
            for image in images:
                models.CampImage.objects.create(camp=obj, image=image)
            obj.save()
            context = self.get_context_data()
            context["form"] = corefrom.CampForm()
            return render(
                request=request,
                template_name="superadmin\create_new_camp_sidebar_edit.html",
                context=context,
            )



class Session(View):
    template_name = "superadmin\manage_sessions.html"
    context = {}

    def get(self, request, *args, **kwargs):
        context = self.context
        context["session"] = models.CampSession.objects.filter(
            camp=kwargs["id"],
        )
        context["camp"] = models.Camp.objects.get(pk=kwargs["id"])
        return render(
            request=request,
            template_name=self.template_name,
            context=self.context,
        )

