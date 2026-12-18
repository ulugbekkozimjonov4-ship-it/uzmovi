from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model
from django.contrib import admin
from .models import *


class YiliAdminTests(TestCase):
    def test_admin_can_add_year(self):
        user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(user)

        response = self.client.post(
            '/admin/uzmoviy/yili/add/',
            {'yil': 2031, '_save': 'Saqlash'},
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Yili.objects.filter(yil=2031).exists())


class MovieReferenceAdminTests(TestCase):
    def test_movie_reference_models_are_registered_in_admin(self):
        for model in (Janri, Mamlakati, Tili, Categoriya):
            self.assertIn(model, admin.site._registry)

    def test_admin_can_add_movie_reference_values(self):
        user = get_user_model().objects.create_superuser(
            username='reference-admin',
            email='reference-admin@example.com',
            password='test-password',
        )
        self.client.force_login(user)

        responses = (
            self.client.post(
                '/admin/uzmoviy/janri/add/',
                {'janr_nomi': 'Drama', '_save': 'Saqlash'},
            ),
            self.client.post(
                '/admin/uzmoviy/mamlakati/add/',
                {'mamlakat_nomi': 'Turkiye', '_save': 'Saqlash'},
            ),
            self.client.post(
                '/admin/uzmoviy/tili/add/',
                {'til_nomi': 'Turkcha', '_save': 'Saqlash'},
            ),
            self.client.post(
                '/admin/uzmoviy/categoriya/add/',
                {'kino_categoriyasi': 'Serial', '_save': 'Saqlash'},
            ),
        )

        for response in responses:
            self.assertEqual(response.status_code, 302)

        self.assertTrue(Janri.objects.filter(janr_nomi='Drama').exists())
        self.assertTrue(Mamlakati.objects.filter(mamlakat_nomi='Turkiye').exists())
        self.assertTrue(Tili.objects.filter(til_nomi='Turkcha').exists())
        self.assertTrue(Categoriya.objects.filter(kino_categoriyasi='Serial').exists())


class PageViewTests(TestCase):
    def test_splash_page_loads(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'splash.html')

    def test_home_page_loads(self):
        response = self.client.get('/home/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')
        self.assertContains(response, 'aria-label="Asosiy navigatsiya"')
        self.assertContains(response, 'Kino olamiga xush kelibsiz')

    def test_news_page_loads_and_displays_admin_news(self):
        news = Yangiliklar.objects.create(
            sarlavha='Yangi kino treyleri',
            rasm='yangiliklar/trailer.jpg',
            kategoriya='Treyler',
            matn='Yangi treyler e\'lon qilindi.',
        )

        response = self.client.get('/yangililar/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'yangililar.html')
        self.assertContains(response, news.sarlavha)
        self.assertContains(response, news.kategoriya)

    def test_nav_page_loads(self):
        response = self.client.get('/nav/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'UZMOVI')
        self.assertContains(response, 'Bosh sahifa')

    def test_nav_page_lists_database_genres_as_links(self):
        genre = Janri.objects.create(janr_nomi='Sarguzasht')
        category = Categoriya.objects.create(kino_categoriyasi='Tarjima kinolar')
        country = Mamlakati.objects.create(mamlakat_nomi='Yaponiya')

        response = self.client.get('/nav/')

        self.assertContains(response, genre.janr_nomi)
        self.assertContains(response, f'/janr/{genre.id}/')
        self.assertContains(response, category.kino_categoriyasi)
        self.assertContains(response, f'/kinolar/kategoriya/{category.id}/')
        self.assertContains(response, '/kinolar/')
        self.assertContains(response, country.mamlakat_nomi)
        self.assertContains(response, f'/mamlakat/{country.id}/')

    def test_genre_page_shows_only_movies_of_selected_genre(self):
        genre = Janri.objects.create(janr_nomi='Drama')
        other_genre = Janri.objects.create(janr_nomi='Komediya')
        year = Yili.objects.create(yil=2026)
        country = Mamlakati.objects.create(mamlakat_nomi='O‘zbekiston')
        language = Tili.objects.create(til_nomi='O‘zbek')
        category = Categoriya.objects.create(kino_categoriyasi='Film')
        selected_movie = Movies.objects.create(
            kino_rasmi='kino/drama.jpg',
            kino_nomi='Drama filmi',
            kino_haqida_qisqacha='Drama',
            janri=genre,
            yil=year,
            mamlakat=country,
            tili=language,
            kino_categoriyasi=category,
        )
        Movies.objects.create(
            kino_rasmi='kino/comedy.jpg',
            kino_nomi='Komediya filmi',
            kino_haqida_qisqacha='Komediya',
            janri=other_genre,
            yil=year,
            mamlakat=country,
            tili=language,
            kino_categoriyasi=category,
        )

        response = self.client.get(f'/janr/{genre.id}/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'janr_boyicha.html')
        self.assertContains(response, selected_movie.kino_nomi)
        self.assertNotContains(response, 'Komediya filmi')

    def test_movies_page_lists_movies_and_filters_by_category(self):
        genre = Janri.objects.create(janr_nomi='Drama')
        year = Yili.objects.create(yil=2026)
        country = Mamlakati.objects.create(mamlakat_nomi='O‘zbekiston')
        language = Tili.objects.create(til_nomi='O‘zbek')
        selected_category = Categoriya.objects.create(
            kino_categoriyasi='Tarjima kinolar',
        )
        other_category = Categoriya.objects.create(
            kino_categoriyasi='Premyeralar',
        )

        def create_movie(name, category):
            return Movies.objects.create(
                kino_rasmi=f'kino/{name}.jpg',
                kino_nomi=name,
                kino_haqida_qisqacha=name,
                janri=genre,
                yil=year,
                mamlakat=country,
                tili=language,
                kino_categoriyasi=category,
            )

        selected_movie = create_movie('Tarjima filmi', selected_category)
        other_movie = create_movie('Premyera filmi', other_category)

        all_response = self.client.get('/kinolar/')
        self.assertEqual(all_response.status_code, 200)
        self.assertContains(all_response, selected_movie.kino_nomi)
        self.assertContains(all_response, other_movie.kino_nomi)

        category_response = self.client.get(
            f'/kinolar/kategoriya/{selected_category.id}/',
        )
        self.assertEqual(category_response.status_code, 200)
        self.assertContains(category_response, selected_movie.kino_nomi)
        self.assertNotContains(category_response, other_movie.kino_nomi)

    def test_country_page_shows_only_movies_from_selected_country(self):
        genre = Janri.objects.create(janr_nomi='Drama')
        year = Yili.objects.create(yil=2026)
        selected_country = Mamlakati.objects.create(
            mamlakat_nomi='Yaponiya',
        )
        other_country = Mamlakati.objects.create(
            mamlakat_nomi='Fransiya',
        )
        language = Tili.objects.create(til_nomi='O‘zbek')
        category = Categoriya.objects.create(kino_categoriyasi='Film')

        def create_movie(name, country):
            return Movies.objects.create(
                kino_rasmi=f'kino/{name}.jpg',
                kino_nomi=name,
                kino_haqida_qisqacha=name,
                janri=genre,
                yil=year,
                mamlakat=country,
                tili=language,
                kino_categoriyasi=category,
            )

        selected_movie = create_movie('Yaponiya filmi', selected_country)
        other_movie = create_movie('Fransiya filmi', other_country)

        response = self.client.get(f'/mamlakat/{selected_country.id}/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, selected_movie.kino_nomi)
        self.assertNotContains(response, other_movie.kino_nomi)

    def test_nav_page_displays_stories_from_database(self):
        story = Story.objects.create(
            img='https://story.uzmovi.net/story.jpg',
            story_nom='Qiruvchi hind',
        )

        response = self.client.get('/nav/')

        self.assertContains(
            response,
            '<div class="swiper storySwiper">',
        )
        self.assertContains(response, '<div class="swiper-slide story-slide">')
        self.assertContains(response, 'new Swiper(storySwiper')
        self.assertContains(response, story.img.url)
        self.assertContains(response, 'Qiruvchi hind')

    def test_nav_page_uses_media_url_for_uploaded_story_images(self):
        Story.objects.create(
            img=SimpleUploadedFile('story.jpg', b'image-data', content_type='image/jpeg'),
            story_nom='Yuklangan rasm',
        )

        response = self.client.get('/nav/')

        self.assertContains(response, 'src="/media/story/')
        self.assertContains(response, 'alt="Yuklangan rasm"')

    def test_home_page_displays_stories_in_navigation(self):
        Story.objects.create(
            img='https://story.uzmovi.net/home-story.jpg',
            story_nom='Home hikoyasi',
        )

        response = self.client.get('/home/')

        self.assertContains(response, 'https://story.uzmovi.net/home-story.jpg')
        self.assertContains(response, 'Home hikoyasi')

    def test_home_page_displays_movies_from_database(self):
        genre = Janri.objects.create(janr_nomi='Drama')
        movie = Movies.objects.create(
            kino_rasmi='kino/admin-film.jpg',
            kino_nomi='Admin filmi',
            kino_haqida_qisqacha='Admin paneldan qo‘shilgan film',
            janri=genre,
            yil=Yili.objects.create(yil=2026),
            mamlakat=Mamlakati.objects.create(mamlakat_nomi='O‘zbekiston'),
            tili=Tili.objects.create(til_nomi='O‘zbek'),
            kino_categoriyasi=Categoriya.objects.create(kino_categoriyasi='Film'),
        )
        Movies.objects.create(
            kino_rasmi='kino/admin-film-2.jpg',
            kino_nomi='Ikkinchi admin filmi',
            kino_haqida_qisqacha='Ikkinchi film',
            janri=genre,
            yil=movie.yil,
            mamlakat=movie.mamlakat,
            tili=movie.tili,
            kino_categoriyasi=movie.kino_categoriyasi,
        )

        response = self.client.get('/home/')

        self.assertContains(response, movie.kino_nomi)
        self.assertContains(response, movie.kino_rasmi.url)
        self.assertContains(response, genre.janr_nomi)
        self.assertContains(response, '<span class="movie-rank">1</span>')
        self.assertContains(response, '<span class="movie-rank">2</span>')

    def test_detail_page_displays_movie_fields_from_admin_managed_movie(self):
        story = Story.objects.create(
            img='story/detail-story.jpg',
            story_nom='Detail hikoya',
        )
        movie = Movies.objects.create(
            kino_rasmi='kino/detail-film.jpg',
            kino_nomi='Tafsilot filmi',
            kino_haqida_qisqacha='Film haqida',
            janri=Janri.objects.create(janr_nomi='Sarguzasht'),
            yil=Yili.objects.create(yil=2026),
            mamlakat=Mamlakati.objects.create(mamlakat_nomi='O‘zbekiston'),
            tili=Tili.objects.create(til_nomi='O‘zbek'),
            kino_categoriyasi=Categoriya.objects.create(kino_categoriyasi='Serial'),
            davomiyligi='2 soat',
            yosh_chegarasi='16+',
        )

        response = self.client.get(f'/detail_view/{movie.id}/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Tafsilot filmi')
        self.assertContains(response, 'O‘zbek')
        self.assertContains(response, '2 soat')
        self.assertContains(response, '16+')
        self.assertContains(response, story.img.url)
        self.assertContains(response, 'Detail hikoya')

    def test_multfilm_card_opens_separate_detail_page(self):
        multfilm = MultfilmSwiper.objects.create(
            rasm='multfilm_swiper/cartoon.jpg',
            nomi='Yangi multfilm',
            faol=True,
        )

        home_response = self.client.get('/home/')
        self.assertContains(
            home_response,
            f'/multfilm/{multfilm.id}/',
        )

        detail_response = self.client.get(f'/multfilm/{multfilm.id}/')

        self.assertEqual(detail_response.status_code, 200)
        self.assertTemplateUsed(detail_response, 'multfilm_detail_view.html')
        self.assertContains(detail_response, multfilm.nomi)
