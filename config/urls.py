from django.contrib import admin
from django.urls import path
from core.views import entry, home, language_select, set_language


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", entry, name="entry"),
    path("language/", language_select, name="language_select"),
    path("set-language/", set_language, name="set_language"),
    path("home/", home, name="home"),
]
