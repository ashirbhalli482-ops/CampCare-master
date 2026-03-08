from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required,user_passes_test
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm
from django.contrib.auth import get_user_model
User = get_user_model()  # Use custom User model
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import BadHeaderError, send_mail
from django.db.models.query_utils import Q
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.utils.decorators import method_decorator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.views import View, generic
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from core import forms, models
from core import token as Token
from project import settings
from project.settings import LOGIN_URL
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode



class RedirectLogin(generic.RedirectView):
    url = "/"

    def get_redirect_url(self, *args, **kwargs):
        # ALL RESTRICTIONS REMOVED - no role-based redirection, always goes to home
        return self.url


class CustomLoginView(auth_views.LoginView):
    def get(self, request, *args, **kwargs):
        if self.request.user.is_authenticated:
            return redirect("RedirectLogin")
        else:
            return super().get(request, *args, **kwargs)


class signup(View):
    template_name = "registration/signup.html"
    context = {}

    def get(self, request):
        form = forms.NewUserForm()
        context = self.context
        context["form"] = form
        return render(
            request=request,
            template_name=self.template_name,
            context=context,
        )

    def post(self, request):
        form = forms.NewUserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()
            subject = "Activation link has been sent to your email id"
            message = render_to_string(
                "password/acc_active_email.html",
                {
                    "user": user,
                    "domain": settings.DOMAIN,
                    "uid": urlsafe_base64_encode(force_bytes(user.pk)),
                    "token": Token.account_activation_token.make_token(user),
                },
            )
            to_email = form.cleaned_data.get("email")
            send_mail(subject, message, settings.EMAIL_HOST_USER, [to_email])
            return HttpResponse(
                "Please confirm your email address to complete the registration",
            )
        print(form.errors)
        context = self.context
        context["register_form"] = form
        return render(
            request=request,
            template_name=self.template_name,
            context=context,
        )


def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    if user is not None and Token.account_activation_token.check_token(user, token):
        user.is_active = True
        user.save()
        return render(request, "password/acc_activated.html")
    else:
        return HttpResponse("Activation link is invalid!")


class index(generic.TemplateView):
    template_name = "core/index.html"



class Camps(generic.TemplateView):
    template_name = "core/camps.html"



class CampDetail(View):
    template_name = "core\camp-details.html"
    context = {}

    def get(self, request, *args, **kwargs):
        print("here")
        context = self.context
        context["camp"] = models.Camp.objects.get(pk=kwargs["id"])
        context["campimg"] = models.CampImage.objects.filter(
            camp__pk=kwargs["id"],
        )
        return render(
            request=request,
            template_name=self.template_name,
            context=self.context,
        )



class ContactUs(View):
    template_name = "core/contact-us.html/"
    def get(self,request):
        return render(
                request=request,
                template_name=self.template_name,
            )
    def post(self,request):
        form = forms.ContactUsForm(request.POST)
        if form.is_valid():
            form.save()
            subject = request.POST['subject']
            message = render_to_string(
                'registration/contactus.html', {
                    'domain': settings.DOMAIN,
                    'name' : request.POST['name'],
                    'email' : request.POST['email'],
                    'message' : request.POST["message"],
                },
            )
            send_mail(subject,message,settings.EMAIL_HOST_USER,["tahasarfraz6@gmail.com"],
        )
        print("send")
        return redirect("/ContactUs")
        


class FAQs(View):
    template_name = "core/faqs.html/"
    def get(self,request):
        return render(
                request=request,
                template_name=self.template_name,
            )
