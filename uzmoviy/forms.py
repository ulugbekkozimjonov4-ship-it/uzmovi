from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import Movies, MultfilmSwiper, Yangiliklar, Reklama


class DashboardUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={"placeholder": "email@example.com"}),
    )

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.order_fields(("username", "email", "password1", "password2"))
        self.fields["username"].widget.attrs["placeholder"] = "Foydalanuvchi nomi"
        self.fields["password1"].widget.attrs["placeholder"] = "Parol"
        self.fields["password2"].widget.attrs["placeholder"] = "Parolni takrorlang"


class DashboardModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "dashboard-control"


class DashboardMovieForm(DashboardModelForm):
    class Meta:
        model = Movies
        fields = (
            "kino_nomi",
            "kino_rasmi",
            "kino_haqida_qisqacha",
            "janri",
            "yil",
            "mamlakat",
            "tili",
            "kino_categoriyasi",
            "davomiyligi",
            "yosh_chegarasi",
        )


class DashboardNewsForm(DashboardModelForm):
    class Meta:
        model = Yangiliklar
        fields = ("sarlavha", "rasm", "kategoriya", "matn")


class DashboardCartoonForm(DashboardModelForm):
    class Meta:
        model = MultfilmSwiper
        fields = (
            "nomi",
            "rasm",
            "janrlar",
            "davlatlar",
            "yili",
            "tili",
            "davomiyligi",
            "yosh_chegarasi",
            "qisqacha",
            "tartib",
            "faol",
        )


class DashboardAdvertisementForm(DashboardModelForm):
    video = forms.FileField(required=True)

    class Meta:
        model = Reklama
        fields = ("nomi", "video", "havola", "tartib", "faol")
