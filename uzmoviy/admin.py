
from django.contrib import admin
from .models import (
    Story,
    Main_banner,
    Movies,
    Janri,
    Mamlakati,
    Tili,
    Categoriya,
    Top10,
    MultfilmSwiper,
    Yangiliklar,
    MultfilmRejissyor,
    MultfilmAktyor,
    MultfilmQisqaVideo,
    Yili,
    Reklama,
)


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ("id",)


@admin.register(Main_banner)
class MainBannerAdmin(admin.ModelAdmin):
    list_display = ("id",)


@admin.register(Movies)
class MoviesAdmin(admin.ModelAdmin):
    list_display = ("id",)


@admin.register(Janri)
class JanriAdmin(admin.ModelAdmin):
    list_display = ("janr_nomi",)
    search_fields = ("janr_nomi",)
    ordering = ("janr_nomi",)


@admin.register(Mamlakati)
class MamlakatiAdmin(admin.ModelAdmin):
    list_display = ("mamlakat_nomi",)
    search_fields = ("mamlakat_nomi",)
    ordering = ("mamlakat_nomi",)


@admin.register(Tili)
class TiliAdmin(admin.ModelAdmin):
    list_display = ("til_nomi",)
    search_fields = ("til_nomi",)
    ordering = ("til_nomi",)


@admin.register(Categoriya)
class CategoriyaAdmin(admin.ModelAdmin):
    list_display = ("kino_categoriyasi",)
    search_fields = ("kino_categoriyasi",)
    ordering = ("kino_categoriyasi",)


@admin.register(Yili)
class YiliAdmin(admin.ModelAdmin):
    list_display = ("yil",)
    ordering = ("-yil",)


@admin.register(Top10)
class Top10Admin(admin.ModelAdmin):
    list_display = ("id",)


class MultfilmRejissyorInline(admin.TabularInline):
    model = MultfilmRejissyor
    extra = 1


class MultfilmAktyorInline(admin.TabularInline):
    model = MultfilmAktyor
    extra = 1


class MultfilmQisqaVideoInline(admin.TabularInline):
    model = MultfilmQisqaVideo
    extra = 1


@admin.register(MultfilmSwiper)
class MultfilmSwiperAdmin(admin.ModelAdmin):
    list_display = ("nomi", "yili", "tartib", "faol")
    list_editable = ("tartib", "faol")
    inlines = (
        MultfilmRejissyorInline,
        MultfilmAktyorInline,
        MultfilmQisqaVideoInline,
    )
    list_filter = ("faol", "yili", "tili")
    search_fields = ("nomi", "qisqacha")
    ordering = ("tartib",)


@admin.register(Yangiliklar)
class YangiliklarAdmin(admin.ModelAdmin):
    list_display = ("sarlavha", "kategoriya", "sana")
    search_fields = ("sarlavha", "matn")
    list_filter = ("kategoriya", "sana")
    readonly_fields = ("sana",)
    ordering = ("-sana",)


@admin.register(Reklama)
class ReklamaAdmin(admin.ModelAdmin):
    list_display = ("nomi", "video", "tartib", "faol")
    list_editable = ("tartib", "faol")
    list_filter = ("faol",)
    search_fields = ("nomi",)
