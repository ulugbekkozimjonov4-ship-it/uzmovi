from django.conf import settings
from django.contrib.admin import AdminSite
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from .admin_forms import UzmoviAdminAuthenticationForm


class UzmoviAdminSite(AdminSite):
    pin_session_key = "_uzmoviy_admin_pin_verified"

    def __init__(self, name="admin"):
        super().__init__(name)
        self.login_form = UzmoviAdminAuthenticationForm

    def login(self, request, extra_context=None):
        if not request.session.get(self.pin_session_key):
            if request.method == "POST":
                entered_pin = request.POST.get("pin", "")
                configured_pin = str(getattr(settings, "ADMIN_PIN", "1202"))

                if entered_pin == configured_pin:
                    request.session[self.pin_session_key] = True
                    next_url = request.POST.get("next") or request.GET.get("next")
                    if not url_has_allowed_host_and_scheme(
                        next_url or "",
                        allowed_hosts={request.get_host()},
                        require_https=request.is_secure(),
                    ):
                        next_url = reverse("admin:index", current_app=self.name)
                    return redirect(next_url)

                extra_context = {
                    **(extra_context or {}),
                    "pin_error": "Raqamli parol noto‘g‘ri.",
                }

            next_url = request.GET.get("next") or ""
            if not url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                next_url = ""

            context = {
                **self.each_context(request),
                "title": "Xavfsizlik kodi",
                "subtitle": None,
                "next": next_url,
                **(extra_context or {}),
            }
            request.current_app = self.name
            return render(request, "admin/pin_login.html", context)

        return super().login(request, extra_context)

    def logout(self, request, extra_context=None):
        request.session.pop(self.pin_session_key, None)
        return super().logout(request, extra_context)
