from django.contrib import admin
from django.urls import path

from core.views import entry, home, language_select, set_language

from core.account_views import (
    choose_role,
    register_worker,
    register_employer,
    registration_success,
)

from core.auth_views import login_view, logout_view

from core.dashboard_views import (
    dashboard_home,
    worker_dashboard,
    employer_dashboard,
    create_job,
    apply_job,
    update_application,
)


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", entry, name="entry"),
    path("language/", language_select, name="language_select"),
    path("set-language/", set_language, name="set_language"),
    path("home/", home, name="home"),

    path("choose-role/", choose_role, name="choose_role"),
    path("register/worker/", register_worker, name="register_worker"),
    path("register/employer/", register_employer, name="register_employer"),

    path(
        "registration-success/",
        registration_success,
        name="registration_success"
    ),

    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),

    path("dashboard/", dashboard_home, name="dashboard"),
    path("dashboard/worker/", worker_dashboard, name="worker_dashboard"),
    path("dashboard/employer/", employer_dashboard, name="employer_dashboard"),

    path(
        "dashboard/employer/post-job/",
        create_job,
        name="create_job"
    ),

    path("jobs/<int:job_id>/apply/", apply_job, name="apply_job"),

    path(
        "applications/<int:application_id>/update/",
        update_application,
        name="update_application"
    ),
]
