
from django.db import models


class Story(models.Model):
    img = models.ImageField(upload_to="story")
    story_nom = models.CharField(max_length=100)

    def __str__(self):
        return self.story_nom


class Main_banner(models.Model):
    img = models.ImageField(upload_to="banner")
    banner_nom = models.CharField(max_length=100)
    banner_text = models.TextField()

    def __str__(self):
        return self.banner_nom


class Categoriya(models.Model):
    kino_categoriyasi = models.CharField(max_length=100)

    def __str__(self):
        return self.kino_categoriyasi


class Janri(models.Model):
    janr_nomi = models.CharField(max_length=100)

    def __str__(self):
        return self.janr_nomi


class Tili(models.Model):
    til_nomi = models.CharField(max_length=100)

    def __str__(self):
        return self.til_nomi


class Mamlakati(models.Model):
    mamlakat_nomi = models.CharField(max_length=100)

    def __str__(self):
        return self.mamlakat_nomi


class Yili(models.Model):
    yil = models.PositiveIntegerField()

    def __str__(self):
        return str(self.yil)


class Rejissyor(models.Model):
    ism = models.CharField(max_length=100)
    rasm = models.ImageField(upload_to="rejissyorlar")

    def __str__(self):
        return self.ism


class Aktyor(models.Model):
    ism = models.CharField(max_length=100)
    rasm = models.ImageField(upload_to="aktyorlar")

    def __str__(self):
        return self.ism


class Movies(models.Model):
    kino_rasmi = models.ImageField(upload_to="kino")
    kino_nomi = models.CharField(max_length=100)
    kino_haqida_qisqacha = models.TextField()

    janri = models.ForeignKey(Janri, on_delete=models.CASCADE)
    yil = models.ForeignKey(Yili, on_delete=models.CASCADE)
    mamlakat = models.ForeignKey(Mamlakati, on_delete=models.CASCADE)
    tili = models.ForeignKey(Tili, on_delete=models.CASCADE)
    kino_categoriyasi = models.ForeignKey(Categoriya, on_delete=models.CASCADE)

    davomiyligi = models.CharField(max_length=50, blank=True)
    yosh_chegarasi = models.CharField(max_length=10, blank=True)

    qisqa_videolar = models.ManyToManyField(
        Story, blank=True, related_name="movies"
    )

    rejissyorlar = models.ManyToManyField(
        Rejissyor, blank=True, related_name="movies"
    )

    aktyorlar = models.ManyToManyField(
        Aktyor, blank=True, related_name="movies"
    )

    def __str__(self):
        return self.kino_nomi


class Top10(models.Model):
    DAVR_TURLARI = (
        ("kunlik", "Kunlik"),
        ("haftalik", "Haftalik"),
        ("oylik", "Oylik"),
    )

    movie = models.ForeignKey(
        Movies,
        on_delete=models.CASCADE,
        related_name="top10_entries"
    )

    davr = models.CharField(
        max_length=10,
        choices=DAVR_TURLARI,
        default="kunlik"
    )

    tartib = models.PositiveSmallIntegerField(default=1)
    faol = models.BooleanField(default=True)

    class Meta:
        ordering = ("davr", "tartib")
        unique_together = ("davr", "tartib")
        verbose_name = "Top 10"
        verbose_name_plural = "Top 10"

    def __str__(self):
        return f"{self.tartib}. {self.movie.kino_nomi} ({self.get_davr_display()})"

class MultfilmSwiper(models.Model):
    rasm = models.ImageField(upload_to="multfilm_swiper")
    nomi = models.CharField(max_length=200)
    janrlar = models.CharField(max_length=500, blank=True)
    davlatlar = models.CharField(max_length=500, blank=True)
    yili = models.ForeignKey(Yili, on_delete=models.SET_NULL, null=True, blank=True)
    tili = models.ForeignKey(Tili, on_delete=models.SET_NULL, null=True, blank=True)
    davomiyligi = models.CharField(max_length=50, blank=True)
    yosh_chegarasi = models.CharField(max_length=10, blank=True)
    qisqacha = models.TextField(blank=True)
    tartib = models.PositiveIntegerField(default=1)
    faol = models.BooleanField(default=True)

    class Meta:
        ordering = ["tartib"]
        verbose_name = "Multfilm slayderi"
        verbose_name_plural = "Multfilm slayderlari"

    def __str__(self):
        return self.nomi


class MultfilmRejissyor(models.Model):
    multfilm = models.ForeignKey(
        MultfilmSwiper,
        on_delete=models.CASCADE,
        related_name="rejissyor_kartalari",
    )
    ism = models.CharField(max_length=200)
    rasm = models.ImageField(upload_to="rejissyorlar")

    def __str__(self):
        return self.ism


class MultfilmAktyor(models.Model):
    multfilm = models.ForeignKey(
        MultfilmSwiper,
        on_delete=models.CASCADE,
        related_name="aktyor_kartalari",
    )
    ism = models.CharField(max_length=200)
    rasm = models.ImageField(upload_to="aktyorlar")

    def __str__(self):
        return self.ism


class MultfilmQisqaVideo(models.Model):
    multfilm = models.ForeignKey(
        MultfilmSwiper,
        on_delete=models.CASCADE,
        related_name="qisqa_video_kartalari",
    )
    nomi = models.CharField(max_length=200)
    rasm = models.ImageField(upload_to="story")

    def __str__(self):
        return self.nomi

class Yangiliklar(models.Model):
    sarlavha = models.CharField(max_length=200)
    rasm = models.ImageField(upload_to="yangiliklar")
    kategoriya = models.CharField(max_length=100, default="Kino olamidan")
    matn = models.TextField()
    sana = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-sana", "-id"]
        verbose_name = "Kino yangiligi"
        verbose_name_plural = "Kino yangiliklari"

    def __str__(self):
        return self.sarlavha


class Reklama(models.Model):
    video = models.FileField(upload_to="reklama/video", blank=True, null=True)
    nomi = models.CharField(max_length=200)
    havola = models.URLField(blank=True)
    tartib = models.PositiveIntegerField(default=1)
    faol = models.BooleanField(default=True)

    class Meta:
        ordering = ("tartib", "-id")
        verbose_name = "Reklama"
        verbose_name_plural = "Reklamalar"

    def __str__(self):
        return self.nomi
