from django import forms
from .models import Film
import datetime

class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = ['nomi', 'rejissyor', 'chiqarilgan_yil', 'janr', 'reyting', 'faol']

    def clean_nomi(self):
        nomi:str = self.cleaned_data.get('nomi')
        if not nomi or nomi.strip() == "":
            raise forms.ValidationError("Film nomi bosh bo'lishi mumkin emas")
        return nomi
    
    def clean_chiqarilgan_yil(self):
        yil = self.cleaned_data.get('chiqarilgan_yil')
        joriy_yil = datetime.date.today().year
        if yil > joriy_yil:
            raise forms.ValidationError(f"Chiqarilgan yil {joriy_yil} dan katta bo'lishi mumkin emas!")
        return yil