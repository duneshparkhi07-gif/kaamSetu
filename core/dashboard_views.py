from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Job, JobApplication
from .forms import JobForm


DASHBOARD_UI = {
    "hi": {
        "worker_heading": "कामगार डैशबोर्ड",
        "employer_heading": "काम देने वाले का डैशबोर्ड",
        "hello": "नमस्ते",
        "available_jobs": "उपलब्ध काम",
        "my_applications": "मेरे आवेदन",
        "my_jobs": "मेरे पोस्ट किए काम",
        "post_job": "➕ नया काम पोस्ट करें",
        "apply": "इस काम के लिए आवेदन करें",
        "applied": "आवेदन भेजा गया",
        "no_jobs": "अभी कोई खुला काम उपलब्ध नहीं है।",
        "no_applications": "अभी कोई आवेदन नहीं आया है।",
        "applicants": "आवेदन करने वाले",
        "accept": "✅ स्वीकार करें",
        "reject": "❌ मना करें",
        "wage": "रोज़ की मज़दूरी",
        "location": "काम की जगह",
        "workers": "कामगार चाहिए",
        "date": "काम शुरू होने की तारीख",
        "status": "स्थिति",
        "pending": "जाँच बाकी",
        "accepted": "स्वीकार हुआ",
        "rejected": "मना हुआ",
        "open": "खुला है",
        "filled": "कामगार मिल गए",
        "closed": "बंद है",
        "job_created": "आपका काम सफलतापूर्वक पोस्ट हो गया!",
        "application_sent": "आपका आवेदन भेज दिया गया!",
        "application_exists": "आप पहले ही आवेदन कर चुके हैं।",
        "application_updated": "आवेदन की स्थिति अपडेट हो गई।",
        "job_full": "इस काम के लिए सभी जगह भर चुकी हैं।",
        "job_closed": "यह काम अब उपलब्ध नहीं है।",
        "profile_missing": "आपकी प्रोफ़ाइल नहीं मिली।",
        "create_title": "नया काम पोस्ट करें",
        "create_description": "काम की जानकारी भरें।",
        "save_job": "काम पोस्ट करें",
        "back": "⬅ डैशबोर्ड पर वापस जाएँ",
        "dashboard": "डैशबोर्ड",
        "language": "🌐 भाषा बदलें",
        "logout": "लॉग आउट",
        "applications_count": "कुल आवेदन",
        "worker_count": "कामगार",
        "dashboard_intro": "अपने काम और कमाई को यहाँ देखें।",
        "employer_intro": "अपने काम और कामगारों के आवेदन यहाँ देखें।",
        "job_count": "पोस्ट किए काम",
        "pending_count": "जाँच बाकी आवेदन",
    },

    "mr": {
        "worker_heading": "कामगार डॅशबोर्ड",
        "employer_heading": "काम देणाऱ्याचे डॅशबोर्ड",
        "hello": "नमस्कार",
        "available_jobs": "उपलब्ध कामे",
        "my_applications": "माझे अर्ज",
        "my_jobs": "मी दिलेली कामे",
        "post_job": "➕ नवीन काम द्या",
        "apply": "या कामासाठी अर्ज करा",
        "applied": "अर्ज पाठवला",
        "no_jobs": "सध्या कोणतेही खुले काम उपलब्ध नाही.",
        "no_applications": "अद्याप कोणताही अर्ज आलेला नाही.",
        "applicants": "अर्ज करणारे कामगार",
        "accept": "✅ स्वीकारा",
        "reject": "❌ नकार द्या",
        "wage": "रोजची मजुरी",
        "location": "कामाचे ठिकाण",
        "workers": "कामगार हवेत",
        "date": "काम सुरू होण्याची तारीख",
        "status": "स्थिती",
        "pending": "प्रलंबित",
        "accepted": "स्वीकारले",
        "rejected": "नाकारले",
        "open": "खुले",
        "filled": "कामगार मिळाले",
        "closed": "बंद",
        "job_created": "तुमचे काम यशस्वीरित्या पोस्ट झाले!",
        "application_sent": "तुमचा अर्ज पाठवला गेला!",
        "application_exists": "तुम्ही आधीच अर्ज केला आहे.",
        "application_updated": "अर्जाची स्थिती बदलली आहे.",
        "job_full": "या कामासाठी सर्व जागा भरल्या आहेत.",
        "job_closed": "हे काम आता उपलब्ध नाही.",
        "profile_missing": "तुमची प्रोफाइल सापडली नाही.",
        "create_title": "नवीन काम पोस्ट करा",
        "create_description": "कामाची माहिती भरा.",
        "save_job": "काम पोस्ट करा",
        "back": "⬅ डॅशबोर्डवर परत जा",
        "dashboard": "डॅशबोर्ड",
        "language": "🌐 भाषा बदला",
        "logout": "लॉग आउट",
        "applications_count": "एकूण अर्ज",
        "worker_count": "कामगार",
        "dashboard_intro": "तुमचे काम आणि कमाई येथे पहा.",
        "employer_intro": "तुमची कामे आणि कामगारांचे अर्ज येथे पहा.",
        "job_count": "पोस्ट केलेली कामे",
        "pending_count": "प्रलंबित अर्ज",
    },

    "en": {
        "worker_heading": "Worker Dashboard",
        "employer_heading": "Employer Dashboard",
        "hello": "Hello",
        "available_jobs": "Available Jobs",
        "my_applications": "My Applications",
        "my_jobs": "My Posted Jobs",
        "post_job": "➕ Post a New Job",
        "apply": "Apply for this job",
        "applied": "Applied",
        "no_jobs": "No open jobs are available right now.",
        "no_applications": "No applications received yet.",
        "applicants": "Applicants",
        "accept": "✅ Accept",
        "reject": "❌ Reject",
        "wage": "Daily wage",
        "location": "Work location",
        "workers": "Workers required",
        "date": "Work start date",
        "status": "Status",
        "pending": "Pending",
        "accepted": "Accepted",
        "rejected": "Rejected",
        "open": "Open",
        "filled": "Filled",
        "closed": "Closed",
        "job_created": "Your job has been posted successfully!",
        "application_sent": "Your application has been submitted!",
        "application_exists": "You have already applied.",
        "application_updated": "Application status updated.",
        "job_full": "All available positions have been filled.",
        "job_closed": "This job is no longer available.",
        "profile_missing": "Your profile could not be found.",
        "create_title": "Post a New Job",
        "create_description": "Enter the details of your job.",
        "save_job": "Post Job",
        "back": "⬅ Back to Dashboard",
        "dashboard": "Dashboard",
        "language": "🌐 Change Language",
        "logout": "Log out",
        "applications_count": "Total applications",
        "worker_count": "Workers",
        "dashboard_intro": "View your work opportunities and applications.",
        "employer_intro": "Manage your jobs and worker applications.",
        "job_count": "Posted jobs",
        "pending_count": "Pending applications",
    },
}


def get_language(request):
    language = request.session.get("language", "en")
    return language if language in DASHBOARD_UI else "en"


@login_required(login_url="/login/")
def dashboard_home(request):

    if request.user.is_superuser:
        return redirect("admin:index")

    if hasattr(request.user, "worker_profile"):
        return redirect("worker_dashboard")

    if hasattr(request.user, "employer_profile"):
        return redirect("employer_dashboard")

    messages.error(request, "No worker or employer profile found.")
    return redirect("choose_role")


@login_required(login_url="/login/")
def worker_dashboard(request):

    worker = getattr(request.user, "worker_profile", None)

    if worker is None:
        messages.error(request, "Worker profile not found.")
        return redirect("dashboard")

    language = get_language(request)
    ui = DASHBOARD_UI[language]

    jobs = (
        Job.objects
        .filter(status="OPEN")
        .exclude(applications__worker=worker)
        .select_related("employer")
        .distinct()
    )

    applications = (
        JobApplication.objects
        .filter(worker=worker)
        .select_related("job", "job__employer")
    )

    return render(
        request,
        "worker_dashboard.html",
        {
            "worker": worker,
            "jobs": jobs,
            "applications": applications,
            "ui": ui,
            "language": language,
        }
    )


@login_required(login_url="/login/")
def employer_dashboard(request):

    employer = getattr(request.user, "employer_profile", None)

    if employer is None:
        messages.error(request, "Employer profile not found.")
        return redirect("dashboard")

    language = get_language(request)
    ui = DASHBOARD_UI[language]

    jobs = (
        Job.objects
        .filter(employer=employer)
        .prefetch_related("applications__worker__user")
    )

    applications_count = JobApplication.objects.filter(
        job__employer=employer
    ).count()

    pending_count = JobApplication.objects.filter(
        job__employer=employer,
        status="PENDING"
    ).count()

    return render(
        request,
        "employer_dashboard.html",
        {
            "employer": employer,
            "jobs": jobs,
            "ui": ui,
            "language": language,
            "applications_count": applications_count,
            "pending_count": pending_count,
            "job_count": jobs.count(),
        }
    )


@login_required(login_url="/login/")
def create_job(request):

    employer = getattr(request.user, "employer_profile", None)

    if employer is None:
        messages.error(request, "Employer profile not found.")
        return redirect("dashboard")

    language = get_language(request)
    ui = DASHBOARD_UI[language]

    form = JobForm(
        request.POST or None,
        language=language
    )

    if request.method == "POST" and form.is_valid():
        job = form.save(commit=False)
        job.employer = employer
        job.save()

        messages.success(request, ui["job_created"])
        return redirect("employer_dashboard")

    return render(
        request,
        "post_job.html",
        {
            "form": form,
            "ui": ui,
            "language": language,
        }
    )


@login_required(login_url="/login/")
@require_POST
def apply_job(request, job_id):

    worker = getattr(request.user, "worker_profile", None)

    if worker is None:
        messages.error(request, "Worker profile not found.")
        return redirect("dashboard")

    language = get_language(request)
    ui = DASHBOARD_UI[language]

    job = get_object_or_404(Job, pk=job_id)

    if job.status != "OPEN":
        messages.error(request, ui["job_closed"])
        return redirect("worker_dashboard")

    accepted_count = job.applications.filter(status="ACCEPTED").count()

    if accepted_count >= job.workers_required:
        messages.error(request, ui["job_full"])
        return redirect("worker_dashboard")

    application, created = JobApplication.objects.get_or_create(
        job=job,
        worker=worker
    )

    if created:
        messages.success(request, ui["application_sent"])
    else:
        messages.info(request, ui["application_exists"])

    return redirect("worker_dashboard")


@login_required(login_url="/login/")
@require_POST
def update_application(request, application_id):

    employer = getattr(request.user, "employer_profile", None)

    if employer is None:
        messages.error(request, "Employer profile not found.")
        return redirect("dashboard")

    language = get_language(request)
    ui = DASHBOARD_UI[language]

    new_status = request.POST.get("status")

    if new_status not in ("ACCEPTED", "REJECTED"):
        messages.error(request, "Invalid application status.")
        return redirect("employer_dashboard")

    with transaction.atomic():

        application = get_object_or_404(
            JobApplication.objects.select_related("job"),
            pk=application_id
        )

        job = Job.objects.select_for_update().get(pk=application.job_id)

        if job.employer_id != employer.id:
            messages.error(request, "You cannot manage this application.")
            return redirect("employer_dashboard")

        old_status = application.status

        if new_status == "ACCEPTED" and old_status != "ACCEPTED":

            accepted_count = job.applications.filter(
                status="ACCEPTED"
            ).count()

            if accepted_count >= job.workers_required:
                messages.error(request, ui["job_full"])
                return redirect("employer_dashboard")

        application.status = new_status
        application.save(update_fields=["status"])

        accepted_count = job.applications.filter(
            status="ACCEPTED"
        ).count()

        if accepted_count >= job.workers_required:
            job.status = "FILLED"

        elif job.status == "FILLED":
            job.status = "OPEN"

        job.save(update_fields=["status"])

    messages.success(request, ui["application_updated"])
    return redirect("employer_dashboard")
