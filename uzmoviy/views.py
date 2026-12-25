
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from .forms import (
    DashboardCartoonForm,
    DashboardAdvertisementForm,
    DashboardMovieForm,
    DashboardNewsForm,
    DashboardUserCreationForm,
)
from .models import (
    Story,
    Main_banner,
    Movies,
    Top10,
    MultfilmSwiper,
    Yangiliklar,
    Categoriya,
    Janri,
    Mamlakati,
    Yili,
    Reklama,
)


def navigation_context(request):
    return {
        "genres": Janri.objects.order_by("janr_nomi"),
        "years": Yili.objects.order_by("-yil"),
        "movie_categories": Categoriya.objects.order_by("kino_categoriyasi"),
        "countries": Mamlakati.objects.order_by("mamlakat_nomi"),
    }


def home(request):
    main_banner = Main_banner.objects.all()
    stories = Story.objects.all()
    yangiliklar = Yangiliklar.objects.all()

    movies = Movies.objects.select_related(
        "janri", "yil", "kino_categoriyasi"
    ).order_by("pk")

    top10 = Top10.objects.filter(faol=True).select_related(
        "movie", "movie__kino_categoriyasi"
    )

    multfilmlar = MultfilmSwiper.objects.filter(
        faol=True
    ).order_by("tartib")
    reklamalar = Reklama.objects.filter(faol=True).order_by("tartib", "-id")

    return render(request, "home.html", {
        "stories": stories,
        "main_banner": main_banner,
        "movies": movies,
        "top10": top10,
        "multfilmlar": multfilmlar,
        "yangiliklar": yangiliklar,
        "reklamalar": reklamalar,
    })


def yil_boyicha(request, yil):
    movies = Movies.objects.filter(
        yil__yil=yil
    ).select_related(
        "janri",
        "yil",
        "kino_categoriyasi",
    ).order_by("pk")

    return render(request, "yil_boyicha.html", {
        "movies": movies,
        "tanlangan_yil": yil,
        "stories": Story.objects.all(),
    })


def janr_boyicha(request, janr_id):
    janr = get_object_or_404(Janri, pk=janr_id)
    movies = Movies.objects.filter(
        janri=janr
    ).select_related(
        "janri",
        "yil",
        "kino_categoriyasi",
    ).order_by("pk")

    return render(request, "janr_boyicha.html", {
        "movies": movies,
        "tanlangan_janr": janr,
        "stories": Story.objects.all(),
    })


def kinolar(request, category_id=None):
    movies = Movies.objects.select_related(
        "janri",
        "yil",
        "kino_categoriyasi",
    )
    selected_category = None

    if category_id is not None:
        selected_category = get_object_or_404(Categoriya, pk=category_id)
        movies = movies.filter(kino_categoriyasi=selected_category)

    return render(request, "kinolar.html", {
        "movies": movies.order_by("pk"),
        "selected_category": selected_category,
        "stories": Story.objects.all(),
    })


def mamlakat_boyicha(request, country_id):
    country = get_object_or_404(Mamlakati, pk=country_id)
    movies = Movies.objects.filter(
        mamlakat=country
    ).select_related(
        "janri",
        "yil",
        "kino_categoriyasi",
    ).order_by("pk")

    return render(request, "kinolar.html", {
        "movies": movies,
        "selected_country": country,
        "stories": Story.objects.all(),
    })


def splash(request):
    return render(request, "splash.html")


def nav(request):
    stories = Story.objects.all()
    return render(request, "nav.html", {"stories": stories})


def yangililar(request):
    yangiliklar = Yangiliklar.objects.all()
    return render(request, "yangililar.html", {
        "yangiliklar": yangiliklar,
        "stories": Story.objects.all(),
    })


def detail_view(request, id):
    movie = get_object_or_404(
        Movies.objects.select_related(
            "janri", "yil", "mamlakat", "tili", "kino_categoriyasi"
        ),
        id=id,
    )

    return render(request, "detail_view.html", {
        "movie": movie,
        "stories": Story.objects.all(),
    })


def multfilm_detail_view(request, id):
    multfilm = get_object_or_404(
        MultfilmSwiper, id=id, faol=True
    )

    return render(request, "multfilm_detail_view.html", {
        "multfilm": multfilm,
        "stories": Story.objects.all(),
    })


@staff_member_required(login_url="admin:login")
def custom_admin_dashboard(request):
    UserModel = get_user_model()
    user_form = DashboardUserCreationForm()
    movie_form = DashboardMovieForm()
    news_form = DashboardNewsForm()
    cartoon_form = DashboardCartoonForm()
    advertisement_form = DashboardAdvertisementForm()
    open_modal = ""

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add_user":
            if not (request.user.is_superuser or request.user.has_perm("auth.add_user")):
                raise PermissionDenied
            user_form = DashboardUserCreationForm(request.POST)
            if user_form.is_valid():
                user = user_form.save()
                messages.success(request, f"{user.username} foydalanuvchisi qo‘shildi.")
                return redirect("admin_panel")
        elif action in ("add_movie", "add_news", "add_cartoon", "add_advertisement"):
            form_config = {
                "add_movie": (
                    "uzmoviy.add_movies",
                    DashboardMovieForm,
                    "movie_form",
                    "kino",
                ),
                "add_news": (
                    "uzmoviy.add_yangiliklar",
                    DashboardNewsForm,
                    "news_form",
                    "yangilik",
                ),
                "add_cartoon": (
                    "uzmoviy.add_multfilmswiper",
                    DashboardCartoonForm,
                    "cartoon_form",
                    "multfilm",
                ),
                "add_advertisement": (
                    "uzmoviy.add_reklama",
                    DashboardAdvertisementForm,
                    "advertisement_form",
                    "reklama",
                ),
            }
            permission, form_class, form_key, item_label = form_config[action]
            if not (request.user.is_superuser or request.user.has_perm(permission)):
                raise PermissionDenied
            bound_form = form_class(request.POST, request.FILES)
            if bound_form.is_valid():
                bound_form.save()
                messages.success(request, f"{item_label.capitalize()} muvaffaqiyatli qo‘shildi.")
                return redirect("admin:index")
            open_modal = action
            if form_key == "movie_form":
                movie_form = bound_form
            elif form_key == "news_form":
                news_form = bound_form
            elif form_key == "advertisement_form":
                advertisement_form = bound_form
            else:
                cartoon_form = bound_form
        elif action == "delete_user":
            if not (request.user.is_superuser or request.user.has_perm("auth.delete_user")):
                raise PermissionDenied
            user = get_object_or_404(UserModel, pk=request.POST.get("user_id"))
            if user == request.user:
                messages.error(request, "O‘zingizning hisobingizni o‘chira olmaysiz.")
            elif user.is_staff or user.is_superuser:
                messages.error(request, "Admin hisobini bu paneldan o‘chirib bo‘lmaydi.")
            else:
                username = user.username
                user.delete()
                messages.success(request, f"{username} foydalanuvchisi o‘chirildi.")
            return redirect("admin:index")
        elif action == "delete_advertisement":
            if not (request.user.is_superuser or request.user.has_perm("uzmoviy.delete_reklama")):
                raise PermissionDenied
            advertisement = get_object_or_404(Reklama, pk=request.POST.get("advertisement_id"))
            advertisement_name = advertisement.nomi
            if advertisement.video:
                advertisement.video.delete(save=False)
            advertisement.delete()
            messages.success(request, f"{advertisement_name} reklama o‘chirildi.")
            return redirect("admin:index")
        else:
            messages.error(request, "Noma’lum amal so‘rovi.")
            return redirect("admin:index")

    latest_movies = Movies.objects.select_related(
        "janri", "yil", "kino_categoriyasi"
    ).order_by("-pk")[:5]
    latest_news = Yangiliklar.objects.order_by("-sana", "-pk")[:5]
    latest_advertisements = Reklama.objects.order_by("tartib", "-pk")
    can_view_users = (
        request.user.is_superuser
        or request.user.has_perm("auth.view_user")
        or request.user.has_perm("auth.change_user")
    )
    can_add_users = request.user.is_superuser or request.user.has_perm("auth.add_user")
    can_delete_users = (
        request.user.is_superuser or request.user.has_perm("auth.delete_user")
    )
    dashboard_users = (
        UserModel.objects.order_by("-date_joined", "-pk")[:10]
        if can_view_users
        else ()
    )
    stats = {
        "users": UserModel.objects.count(),
        "movies": Movies.objects.count(),
        "news": Yangiliklar.objects.count(),
        "cartoons": MultfilmSwiper.objects.count(),
        "advertisements": Reklama.objects.count(),
        "stories": Story.objects.count(),
    }

    context = {
        "user_form": user_form,
        "movie_form": movie_form,
        "news_form": news_form,
        "cartoon_form": cartoon_form,
        "advertisement_form": advertisement_form,
        "open_modal": open_modal,
        "dashboard_users": dashboard_users,
        "latest_movies": latest_movies,
        "latest_news": latest_news,
        "latest_advertisements": latest_advertisements,
        "stats": stats,
        "can_view_users": can_view_users,
        "can_add_users": can_add_users,
        "can_delete_users": can_delete_users,
        "can_add_movie": request.user.is_superuser
        or request.user.has_perm("uzmoviy.add_movies"),
        "can_add_news": request.user.is_superuser
        or request.user.has_perm("uzmoviy.add_yangiliklar"),
        "can_add_cartoon": request.user.is_superuser
        or request.user.has_perm("uzmoviy.add_multfilmswiper"),
        "can_add_advertisement": request.user.is_superuser
        or request.user.has_perm("uzmoviy.add_reklama"),
        "can_delete_advertisement": request.user.is_superuser
        or request.user.has_perm("uzmoviy.delete_reklama"),
        "chart_data": [
            stats["movies"],
            stats["news"],
            stats["cartoons"],
            stats["stories"],
        ],
    }
    return render(request, "admin.html", context)


