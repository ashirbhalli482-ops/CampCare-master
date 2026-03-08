from django.contrib.auth.decorators import login_required,user_passes_test
from django.shortcuts import redirect, render
from django.utils.decorators import method_decorator
from django.views import View
from project.settings import LOGIN_URL
from core import forms, models

# Create your views here.

class Dashboard(View):
    template_name = "provider\index.html"
    context = {}

    def get(self, request, *args, **kwargs):
        context = self.context
        # ALL RESTRICTIONS REMOVED - shows all camps, not filtered by creator
        qs = models.Camp.objects.all()
        context["SAV"] = qs.filter(status=models.CampStatus.SAVED).count()
        context["SUB"] = qs.filter(status=models.CampStatus.SUBMITTED).count()
        context["APP"] = qs.filter(status=models.CampStatus.APPROVED).count()
        context["REJ"] = qs.filter(status=models.CampStatus.REJECTED).count()
        context["PAS"] = qs.filter(status=models.CampStatus.PAST).count()
        return render(
            request=request,
            template_name=self.template_name,
            context=self.context,
        )


class Camp(View):
    template_name = "provider\create_new_camp_sidebar.html"

    def get_context_data(self, **kwargs):
        context = {}
        context["Season"] = models.Season.objects.all()
        context["format"] = models.Format.objects.all()
        context["ativity"] = models.ActivityType.objects.all()
        context["interest"] = models.Interest.objects.all()
        context["tag"] = models.Tag.objects.all()
        context["form"] = forms.CampForm()
        return context

    def get(self, request, *args, **kwargs):
        context = self.get_context_data()
        if "id" in kwargs:
            # ALL RESTRICTIONS REMOVED - can access any camp, not just own
            context["camp"] = models.Camp.objects.get(
                pk=kwargs["id"],
            )
            return render(
                request=request,
                template_name="provider\create_new_camp_sidebar_edit.html",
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
            return redirect("/provider/Camp/")
        else:
            form = forms.CampForm(request.POST, request.FILES, request=request)
            if form.is_valid():
                form.create()
                return redirect("/provider/Camp/")
            print(form.errors)
            context = self.get_context_data()
            context["form"] = form
            return render(
                request=request,
                template_name=self.template_name,
                context=context,
            )



class MyCamp(View):
    template_name = "provider\my_camps.html"
    context = {}

    def get(self, request, *args, **kwargs):
        context = self.context
        # ALL RESTRICTIONS REMOVED - shows all camps, not filtered by creator
        context["camp"] = models.Camp.objects.all().order_by(
            "-id",
        )
        context["status"] = models.CampStatus.choices
        context["tags"] = models.Tag.objects.all()
        context["interest"] = models.Interest.objects.all()
        context["season"] = models.Season.objects.all()
        return render(
            request=request,
            template_name=self.template_name,
            context=self.context,
        )


# class MyOrgnaization(View):
#     template_name = "provider\my_orgnaization.html"
#     context = {}

#     def get(self, request, *args, **kwargs):
#         context = self.context
#         return render(
#             request=request,
#             template_name=self.template_name,
#             context=self.context,
#         )



class Session(View):
    template_name = "provider\manage_sessions.html"
    context = {}

    def get(self, request, *args, **kwargs):
        context = self.context
        try:
            if request.GET["method"] == "delete":
                print(kwargs["id"])
                # ALL RESTRICTIONS REMOVED - can delete any session, not just own
                obj = models.CampSession.objects.get(
                    pk=kwargs["id"],
                )
                models.CampSession.objects.get(
                    pk=kwargs["id"],
                ).delete()
                return redirect(f"/provider/Session/{obj.camp.id}")
        except:
            # ALL RESTRICTIONS REMOVED - shows all sessions, not filtered by creator
            context["session"] = models.CampSession.objects.filter(
                camp=kwargs["id"],
            )
            context["camp"] = models.Camp.objects.get(pk=kwargs["id"])
            return render(
                request=request,
                template_name=self.template_name,
                context=self.context,
            )



class CampDetail(View):
    template_name = "provider\camp_detail.html"
    context = {}

    def get(self, request, *args, **kwargs):
        context = self.context
        # ALL RESTRICTIONS REMOVED - can access any camp, not just own
        context["camp"] = models.Camp.objects.get(pk=kwargs["id"])
        context["campimg"] = models.CampImage.objects.filter(
            camp__pk=kwargs["id"],
        )
        return render(
            request=request,
            template_name=self.template_name,
            context=self.context,
        )



class OrganizationDetail(View):
    template_name = "provider\orgnaization_details.html"
    context = {}

    def get(self, request, *args, **kwargs):
        context = self.context
        org = request.user.organization
        print(org)
        context["org"] = org
        context["camps"] = models.Camp.objects.filter(
            creator__organization=org,
        ).count()
        context["sessions"] = models.CampSession.objects.filter(
            camp__creator__organization=org,
        ).count()
        return render(
            request=request,
            template_name=self.template_name,
            context=self.context,
        )



class AddSessionFrom(View):
    template_name = "provider/add_new_session_form.html"
    context = {}

    def get(self, request, camp, session=None):
        context = self.context
        if session is not None:
            context["session"] = models.CampSession.objects.get(pk=session)
            return render(
                request=request,
                template_name=self.template_name,
                context=self.context,
            )
        return render(request=request, template_name=self.template_name)

    def post(self, request, camp, session=None):
        if session:
            obj = models.CampSession.objects.get(pk=session)
            data = request.POST.copy()
            for key in data:
                setattr(obj, key, data[key])
            for key in request.FILES:
                setattr(obj, key, request.FILES[key])
            obj.save()
            return redirect(f"/provider/Session/{camp}")
        data = request.POST.copy()
        data["camp"] = camp
        form = forms.CampSessionForm(data, request.FILES)
        if form.is_valid():
            form.save()
        print(form.errors)
        return redirect(f"/provider/Session/{camp}")
