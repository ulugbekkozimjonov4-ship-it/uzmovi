
from django.shortcuts import get_object_or_404, render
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

    return render(request, "home.html", {
        "stories": stories,
        "main_banner": main_banner,
        "movies": movies,
        "top10": top10,
        "multfilmlar": multfilmlar,
        "yangiliklar": yangiliklar,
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
