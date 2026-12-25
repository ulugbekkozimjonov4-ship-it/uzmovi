from django.contrib.admin.forms import AdminAuthenticationForm
from django.contrib.auth import get_user_model


class UzmoviAdminAuthenticationForm(AdminAuthenticationForm):
    def clean(self):
        identifier = self.cleaned_data.get("username")
        if identifier:
            UserModel = get_user_model()
            username = (
                UserModel.objects.filter(email__iexact=identifier)
                .values_list(UserModel.USERNAME_FIELD, flat=True)
                .first()
            )
            if username:
                self.cleaned_data["username"] = username
        return super().clean()
