from django.urls import path
from .views import *

urlpatterns = [
    path("", splash, name="splash"),
    path("admin-panel/", custom_admin_dashboard, name="admin_panel"),
    path('home/', home, name='home'),
    path('nav/', nav, name='nav'),
    path('yangililar/', yangililar, name='yangililar'),
    path("detail_view/<int:id>/", detail_view, name="detail_view"),
    path("multfilm/<int:id>/", multfilm_detail_view, name="multfilm_detail_view"),
    path('yil/<int:yil>/', yil_boyicha, name='yil_boyicha'),
    path('janr/<int:janr_id>/', janr_boyicha, name='janr_boyicha'),
    path('kinolar/', kinolar, name='kinolar'),
    path('kinolar/kategoriya/<int:category_id>/', kinolar, name='kinolar_kategoriya'),
    path('mamlakat/<int:country_id>/', mamlakat_boyicha, name='mamlakat_boyicha'),
]