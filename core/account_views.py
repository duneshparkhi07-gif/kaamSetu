from django.contrib.auth import get_user_model, login
from django.db import IntegrityError, transaction
from django.shortcuts import render, redirect

from .models import WorkerProfile, EmployerProfile
from .forms import WorkerRegistrationForm, EmployerRegistrationForm
from .views import LANGUAGE_TEXT

User = get_user_model()


ACCOUNT_UI = {
    "hi": {
        "role_title": "आप क्या करना चाहते हैं?",
        "role_desc": "नीचे अपना विकल्प चुनें।",
        "worker_title": "मुझे काम चाहिए",
        "worker_desc": "अपने आस-पास काम खोजें।",
        "employer_title": "मुझे कामगार चाहिए",
        "employer_desc": "अपने काम के लिए कामगार खोजें।",
        "worker_form_title": "कामगार पंजीकरण",
        "worker_form_desc": "अपनी जानकारी भरें और काम की तलाश शुरू करें।",
        "employer_form_title": "काम देने वाले का पंजीकरण",
        "employer_form_desc": "अपने बिजनेस की जानकारी भरें।",
        "submit": "खाता बनाएँ ✅",
        "back": "⬅ वापस जाएँ",
        "demo_notice": "ध्यान दें: अभी मोबाइल OTP सत्यापन चालू नहीं है।",
        "success_title": "🎉 आपका खाता बन गया!",
        "worker_success": "आपका कामगार प्रोफ़ाइल सफलतापूर्वक सेव हो गया है।",
        "employer_success": "आपका काम देने वाला प्रोफ़ाइल सफलतापूर्वक सेव हो गया है।",
        "success_note": "मोबाइल नंबर का OTP सत्यापन अभी बाकी है।",
        "continue": "KaamSetu पर आगे बढ़ें",
        "phone_exists": "यह मोबाइल नंबर पहले से रजिस्टर है।",
    },
    "mr": {
        "role_title": "तुम्हाला काय करायचे आहे?",
        "role_desc": "खाली तुमचा पर्याय निवडा.",
        "worker_title": "मला काम पाहिजे",
        "worker_desc": "तुमच्या जवळचे काम शोधा.",
        "employer_title": "मला कामगार पाहिजेत",
        "employer_desc": "तुमच्या कामासाठी कामगार शोधा.",
        "worker_form_title": "कामगार नोंदणी",
        "worker_form_desc": "तुमची माहिती भरा आणि काम शोधायला सुरुवात करा.",
        "employer_form_title": "काम देणाऱ्याची नोंदणी",
        "employer_form_desc": "तुमच्या व्यवसायाची माहिती भरा.",
        "submit": "खाते तयार करा ✅",
        "back": "⬅ मागे जा",
        "demo_notice": "सूचना: सध्या मोबाईल OTP पडताळणी सुरू नाही.",
        "success_title": "🎉 तुमचे खाते तयार झाले!",
        "worker_success": "तुमची कामगार प्रोफाइल यशस्वीरित्या जतन झाली आहे.",
        "employer_success": "तुमची नियोक्ता प्रोफाइल यशस्वीरित्या जतन झाली आहे.",
        "success_note": "मोबाईल नंबरची OTP पडताळणी अजून बाकी आहे.",
        "continue": "KaamSetu वर पुढे जा",
        "phone_exists": "हा मोबाईल नंबर आधीच नोंदणीकृत आहे.",
    },
    "en": {
        "role_title": "What would you like to do?",
        "role_desc": "Choose the option that describes you.",
        "worker_title": "I need work",
        "worker_desc": "Find work opportunities near you.",
        "employer_title": "I need workers",
        "employer_desc": "Find workers for your business.",
        "worker_form_title": "Worker Registration",
        "worker_form_desc": "Enter your details to create a worker account.",
        "employer_form_title": "Employer Registration",
        "employer_form_desc": "Enter your business details to create an employer account.",
        "submit": "Create Account ✅",
        "back": "⬅ Go Back",
        "demo_notice": "Note: Mobile OTP verification is not enabled yet.",
        "success_title": "🎉 Your account has been created!",
        "worker_success": "Your worker profile has been saved successfully.",
        "employer_success": "Your employer profile has been saved successfully.",
        "success_note": "Mobile number OTP verification is still pending.",
        "continue": "Continue to KaamSetu",
        "phone_exists": "This mobile number is already registered.",
    },
}


def get_language(request):
    language = request.session.get("language")
    return language if language in LANGUAGE_TEXT else None


def choose_role(request):
    language = get_language(request)

    if not language:
        return redirect("language_select")

    return render(
        request,
        "choose_role.html",
        {"ui": ACCOUNT_UI[language]}
    )


def register_worker(request):
    language = get_language(request)

    if not language:
        return redirect("language_select")

    form = WorkerRegistrationForm(
        request.POST or None,
        language=language
    )

    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data

        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=data["phone"],
                    first_name=data["full_name"],
                    password=data["password"]
                )

                WorkerProfile.objects.create(
                    user=user,
                    phone=data["phone"],
                    area=data["area"],
                    skill=data["skill"],
                    expected_daily_wage=data["expected_daily_wage"]
                )

        except IntegrityError:
            form.add_error(
                "phone",
                ACCOUNT_UI[language]["phone_exists"]
            )
        else:
            login(request, user)
            request.session["language"] = language
            request.session["account_type"] = "worker"
            return redirect("registration_success")

    return render(
        request,
        "register.html",
        {
            "form": form,
            "ui": ACCOUNT_UI[language],
            "page_title": ACCOUNT_UI[language]["worker_form_title"],
            "page_description": ACCOUNT_UI[language]["worker_form_desc"],
        }
    )


def register_employer(request):
    language = get_language(request)

    if not language:
        return redirect("language_select")

    form = EmployerRegistrationForm(
        request.POST or None,
        language=language
    )

    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data

        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=data["phone"],
                    first_name=data["contact_name"],
                    password=data["password"]
                )

                EmployerProfile.objects.create(
                    user=user,
                    contact_name=data["contact_name"],
                    business_name=data["business_name"],
                    phone=data["phone"],
                    employer_type=data["employer_type"],
                    area=data["area"]
                )

        except IntegrityError:
            form.add_error(
                "phone",
                ACCOUNT_UI[language]["phone_exists"]
            )
        else:
            login(request, user)
            request.session["language"] = language
            request.session["account_type"] = "employer"
            return redirect("registration_success")

    return render(
        request,
        "register.html",
        {
            "form": form,
            "ui": ACCOUNT_UI[language],
            "page_title": ACCOUNT_UI[language]["employer_form_title"],
            "page_description": ACCOUNT_UI[language]["employer_form_desc"],
        }
    )


def registration_success(request):
    language = get_language(request)
    account_type = request.session.get("account_type")

    if not language:
        return redirect("language_select")

    if account_type not in ("worker", "employer"):
        return redirect("choose_role")

    ui = ACCOUNT_UI[language]

    message = (
        ui["worker_success"]
        if account_type == "worker"
        else ui["employer_success"]
    )

    return render(
        request,
        "registration_success.html",
        {
            "ui": ui,
            "success_message": message,
            "name": request.user.first_name,
            "dashboard_url": (
                "worker_dashboard"
                if account_type == "worker"
                else "employer_dashboard"
            ),
        }
    )
