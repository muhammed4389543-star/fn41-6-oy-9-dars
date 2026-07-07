from django.views.generic import TemplateView, ListView, RedirectView
from django.shortcuts import render, redirect
from django.views import View
from .forms import FilmForm
from .models import Film



# Create your views here.

# 1
class BoshSahifaView(TemplateView):
    template_name = 'boshsahifa.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["jami_filmlar"] = Film.objects.count()
        context["faol_filmlar"] = Film.objects.filter(faol=True).count()
        context["top_filmlar"] = Film.objects.order_by('-reyting')[:5]
        context["loyiha_nomi"] = "Online Kinoteatr"
        return context

# 2
class FilmQoshishView(View):
    def get(self, request):
        form = FilmForm()
        return render(request, 'film_qoshish.html', {"form":form})
    
    def post(self, request):
        form = FilmForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("filmlar_royxati")
        return render(request, "film_qoshish.html", {"form":form})
    

# 3
class FilmlarRoyxatiView(ListView):
    model = Film
    template_name = "filmlar_royxati.html"
    context_object_name = "filmlar"

    def get_queryset(self):
        return Film.objects.filter(faol=True).order_by('-reyting')

# 4
class JanrfilmlarView(ListView):
    model = Film
    template_name = "janr_filmlar.html"
    context_object_name = "filmlar"

    def get_queryset(self):
        self.janr_nomi = self.kwargs['janr_nomi']
        return Film.objects.filter(janr__iexact=self.janr_nomi, faol=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['janr_nomi'] = self.janr_nomi
        return context

# 5
class FilmDetailView(View):
    def get(self, request, *args, **kwargs):
        film_id = self.kwargs.get('id')
        film = Film.objects.get(id=film_id)
        return render(request, 'film_detail.html', {'film': film})



# 6
class MoviesRedirectView(RedirectView):
    url = '/filmlar/'
    permanent = True