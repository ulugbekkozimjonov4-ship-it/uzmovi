from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from uzmoviy.views import custom_admin_dashboard
from uzmoviy.admin_site import UzmoviAdminSite

uzmovi_admin = UzmoviAdminSite(name='admin')
uzmovi_admin._registry = admin.site._registry
uzmovi_admin.index = custom_admin_dashboard
admin.site = uzmovi_admin
admin.sites.site = uzmovi_admin

urlpatterns = [
    path('admin/', uzmovi_admin.urls),
    path('', include('uzmoviy.urls')),
    path("", include('authentication.urls')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
