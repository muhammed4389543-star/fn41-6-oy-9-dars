from django.urls import path
from . import views

urlpatterns = [
    path('', views.BoshSahifaView.as_view(), name='bosh_sahifa'),
    path('film/qoshish/', views.FilmQoshishView.as_view(), name='film_qoshish'),
    path('filmlar/', views.FilmlarRoyxatiView.as_view(), name='filmlar_royxati'),
    path('janr/<str:janr_nomi>/', views.JanrfilmlarView.as_view(), name='janr_filmlar'),
    path('film/<int:id>/', views.FilmDetailView.as_view(), name='film_detail'),
    path('movies/', views.MoviesRedirectView.as_view(), name='movies_redirect'),
]