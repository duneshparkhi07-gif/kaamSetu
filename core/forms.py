from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import WorkerProfile, EmployerProfile

User = get_user_model()


FORM_TEXT = {
    "hi": {
        "full_name": "आपका पूरा नाम",
        "contact_name": "आपका नाम",
        "phone": "मोबाइल नंबर (10 अंक)",
        "area": "आपका इलाका / गाँव",
        "skill": "आप कौन सा काम कर सकते हैं?",
        "expected_daily_wage": "रोज़ की मज़दूरी (₹)",
        "business_name": "दुकान / कंपनी का नाम",
        "employer_type": "आप किस तरह का काम देते हैं?",
        "password": "पासवर्ड",
        "confirm_password": "पासवर्ड दोबारा लिखें",
        "invalid_phone": "कृपया 10 अंकों का सही मोबाइल नंबर डालें।",
        "phone_exists": "यह मोबाइल नंबर पहले से रजिस्टर है।",
        "password_match": "दोनों पासवर्ड एक जैसे होने चाहिए।",
    },
    "mr": {
        "full_name": "तुमचे पूर्ण नाव",
        "contact_name": "तुमचे नाव",
        "phone": "मोबाईल नंबर (10 अंक)",
        "area": "तुमचा परिसर / गाव",
        "skill": "तुम्ही कोणते काम करू शकता?",
        "expected_daily_wage": "रोजची मजुरी (₹)",
        "business_name": "दुकान / कंपनीचे नाव",
        "employer_type": "तुम्ही कोणत्या प्रकारचे काम देता?",
        "password": "पासवर्ड",
        "confirm_password": "पासवर्ड पुन्हा लिहा",
        "invalid_phone": "कृपया 10 अंकी योग्य मोबाईल नंबर टाका.",
        "phone_exists": "हा मोबाईल नंबर आधीच नोंदणीकृत आहे.",
        "password_match": "दोन्ही पासवर्ड सारखे असणे आवश्यक आहे.",
    },
    "en": {
        "full_name": "Full name",
        "contact_name": "Your name",
        "phone": "Mobile number (10 digits)",
        "area": "Your area / village",
        "skill": "What work can you do?",
        "expected_daily_wage": "Expected daily wage (₹)",
        "business_name": "Business / company name",
        "employer_type": "Type of employer",
        "password": "Password",
        "confirm_password": "Confirm password",
        "invalid_phone": "Enter a valid 10-digit mobile number.",
        "phone_exists": "This mobile number is already registered.",
        "password_match": "Both passwords must match.",
    },
}


SKILL_LABELS = {
    "hi": [
        ("construction_helper", "निर्माण सहायक"),
        ("mason", "राजमिस्त्री"),
        ("painter", "पेंटर"),
        ("electrician", "इलेक्ट्रिशियन"),
        ("plumber", "प्लंबर"),
        ("loader", "सामान उठाने वाला"),
        ("factory_worker", "फैक्टरी कामगार"),
        ("farm_worker", "खेती मजदूर"),
        ("driver", "ड्राइवर"),
        ("other", "अन्य"),
    ],
    "mr": [
        ("construction_helper", "बांधकाम मदतनीस"),
        ("mason", "गवंडी"),
        ("painter", "रंगकाम करणारे"),
        ("electrician", "इलेक्ट्रिशियन"),
        ("plumber", "प्लंबर"),
        ("loader", "माल चढवणारे"),
        ("factory_worker", "कारखाना कामगार"),
        ("farm_worker", "शेतमजूर"),
        ("driver", "चालक"),
        ("other", "इतर"),
    ],
    "en": list(WorkerProfile.SKILL_CHOICES),
}


EMPLOYER_LABELS = {
    "hi": [
        ("contractor", "ठेकेदार"),
        ("factory", "फैक्टरी"),
        ("construction_company", "निर्माण कंपनी"),
        ("shop", "दुकान / बिजनेस"),
        ("farmer", "किसान"),
        ("other", "अन्य"),
    ],
    "mr": [
        ("contractor", "कंत्राटदार"),
        ("factory", "कारखाना"),
        ("construction_company", "बांधकाम कंपनी"),
        ("shop", "दुकान / व्यवसाय"),
        ("farmer", "शेतकरी"),
        ("other", "इतर"),
    ],
    "en": list(EmployerProfile.EMPLOYER_TYPES),
}


class RegistrationMixin:
    def __init__(self, *args, language="en", **kwargs):
        self.language = language if language in FORM_TEXT else "en"
        super().__init__(*args, **kwargs)

        labels = FORM_TEXT[self.language]

        for field_name, label in labels.items():
            if field_name in self.fields:
                self.fields[field_name].label = label

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()

        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                FORM_TEXT[self.language]["invalid_phone"]
            )

        if User.objects.filter(username=phone).exists():
            raise forms.ValidationError(
                FORM_TEXT[self.language]["phone_exists"]
            )

        return phone

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error(
                "confirm_password",
                FORM_TEXT[self.language]["password_match"]
            )

        if password:
            try:
                validate_password(password)
            except ValidationError as error:
                self.add_error("password", error)

        return cleaned_data


class WorkerRegistrationForm(RegistrationMixin, forms.Form):
    full_name = forms.CharField(max_length=150)
    phone = forms.CharField(max_length=10, min_length=10)
    area = forms.CharField(max_length=120)

    skill = forms.ChoiceField(
        choices=WorkerProfile.SKILL_CHOICES
    )

    expected_daily_wage = forms.IntegerField(
        min_value=1,
        max_value=100000
    )

    password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput()
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput()
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["skill"].choices = SKILL_LABELS[self.language]


class EmployerRegistrationForm(RegistrationMixin, forms.Form):
    contact_name = forms.CharField(max_length=100)
    business_name = forms.CharField(max_length=150)
    phone = forms.CharField(max_length=10, min_length=10)

    employer_type = forms.ChoiceField(
        choices=EmployerProfile.EMPLOYER_TYPES
    )

    area = forms.CharField(max_length=120)

    password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput()
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput()
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["employer_type"].choices = EMPLOYER_LABELS[self.language]

from .models import Job


JOB_FORM_LABELS = {
    "hi": {
        "title": "काम का नाम",
        "category": "किस तरह का काम है?",
        "description": "काम की पूरी जानकारी",
        "area": "काम कहाँ होगा?",
        "daily_wage": "एक दिन की मज़दूरी (₹)",
        "workers_required": "कितने कामगार चाहिए?",
        "work_date": "काम कब शुरू होगा?",
    },
    "mr": {
        "title": "कामाचे नाव",
        "category": "कोणत्या प्रकारचे काम आहे?",
        "description": "कामाची संपूर्ण माहिती",
        "area": "काम कुठे असेल?",
        "daily_wage": "एका दिवसाची मजुरी (₹)",
        "workers_required": "किती कामगार पाहिजेत?",
        "work_date": "काम कधी सुरू होईल?",
    },
    "en": {
        "title": "Job title",
        "category": "Job category",
        "description": "Job description",
        "area": "Work location / area",
        "daily_wage": "Daily wage (₹)",
        "workers_required": "Number of workers needed",
        "work_date": "Work start date",
    },
}


class JobForm(forms.ModelForm):

    class Meta:
        model = Job
        fields = [
            "title",
            "category",
            "description",
            "area",
            "daily_wage",
            "workers_required",
            "work_date",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "work_date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, language="en", **kwargs):
        self.language = language if language in JOB_FORM_LABELS else "en"

        super().__init__(*args, **kwargs)

        labels = JOB_FORM_LABELS[self.language]

        for field_name, label in labels.items():
            self.fields[field_name].label = label

        self.fields["category"].choices = SKILL_LABELS[self.language]

        self.fields["daily_wage"].min_value = 1
        self.fields["daily_wage"].max_value = 100000

        self.fields["workers_required"].min_value = 1
        self.fields["workers_required"].max_value = 500

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})
