from django import forms
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST


LOGIN_TEXT = {
    "hi": {
        "title": "वापस आपका स्वागत है! 👋",
        "description": "अपने मोबाइल नंबर और पासवर्ड से लॉगिन करें।",
        "phone": "रजिस्टर्ड मोबाइल नंबर",
        "password": "आपका पासवर्ड",
        "submit": "लॉगिन करें ✅",
        "invalid": "मोबाइल नंबर या पासवर्ड गलत है।",
        "role_error": "इस खाते में कामगार या काम देने वाले की प्रोफ़ाइल नहीं है।",
        "notice": "अभी मोबाइल OTP लॉगिन उपलब्ध नहीं है।",
        "back": "⬅ वापस जाएँ",
    },
    "mr": {
        "title": "पुन्हा स्वागत आहे! 👋",
        "description": "मोबाईल नंबर आणि पासवर्ड वापरून लॉगिन करा.",
        "phone": "नोंदणीकृत मोबाईल नंबर",
        "password": "तुमचा पासवर्ड",
        "submit": "लॉगिन करा ✅",
        "invalid": "मोबाईल नंबर किंवा पासवर्ड चुकीचा आहे.",
        "role_error": "या खात्याची कामगार किंवा नियोक्ता प्रोफाइल नाही.",
        "notice": "सध्या मोबाईल OTP लॉगिन उपलब्ध नाही.",
        "back": "⬅ मागे जा",
    },
    "en": {
        "title": "Welcome back! 👋",
        "description": "Log in using your registered mobile number and password.",
        "phone": "Registered mobile number",
        "password": "Your password",
        "submit": "Log in ✅",
        "invalid": "Incorrect mobile number or password.",
        "role_error": "This account does not have a worker or employer profile.",
        "notice": "Mobile OTP login is not available yet.",
        "back": "⬅ Go Back",
    },
}


class PhoneLoginForm(forms.Form):

    phone = forms.CharField(
        max_length=10,
        min_length=10,
        label="Mobile number"
    )

    password = forms.CharField(
        widget=forms.PasswordInput(),
        label="Password"
    )

    def __init__(self, *args, language="en", **kwargs):
        self.language = language if language in LOGIN_TEXT else "en"
        super().__init__(*args, **kwargs)

        labels = LOGIN_TEXT[self.language]

        self.fields["phone"].label = labels["phone"]
        self.fields["password"].label = labels["password"]

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "form-control",
                "autocomplete": "off",
            })

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()

        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                LOGIN_TEXT[self.language]["invalid"]
            )

        return phone


def login_view(request):

    language = request.session.get("language")

    if language not in LOGIN_TEXT:
        return redirect("language_select")

    ui = LOGIN_TEXT[language]

    form = PhoneLoginForm(
        request.POST or None,
        language=language
    )

    if request.method == "POST" and form.is_valid():

        user = authenticate(
            request,
            username=form.cleaned_data["phone"],
            password=form.cleaned_data["password"]
        )

        if user is None:
            form.add_error(None, ui["invalid"])

        elif hasattr(user, "worker_profile"):

            login(request, user)
            request.session["language"] = language
            request.session["account_type"] = "worker"

            return redirect("worker_dashboard")

        elif hasattr(user, "employer_profile"):

            login(request, user)
            request.session["language"] = language
            request.session["account_type"] = "employer"

            return redirect("employer_dashboard")

        else:
            form.add_error(None, ui["role_error"])

    return render(
        request,
        "login.html",
        {
            "form": form,
            "ui": ui,
        }
    )


@require_POST
def logout_view(request):
    logout(request)
    return redirect("language_select")
