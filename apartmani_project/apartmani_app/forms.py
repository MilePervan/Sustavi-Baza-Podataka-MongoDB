from django import forms

class UpdateApartmanForm(forms.Form):
    naziv = forms.CharField(max_length=100)
    adresa = forms.CharField(max_length=200)
    grad = forms.CharField(max_length=100)
    broj_osoba = forms.IntegerField(min_value=1)
    cijena = forms.DecimalField(min_value=0)
    status = forms.CharField(max_length=20)

class DeleteApartmanForm(forms.Form):
    confirm_delete = forms.BooleanField(label="Confirm deletion", required=True)


class CreateApartmanForm(forms.Form):
    naziv = forms.CharField(max_length=100)
    adresa = forms.CharField(max_length=255)
    grad = forms.CharField(max_length=100)
    broj_osoba = forms.IntegerField()
    cijena = forms.DecimalField(max_digits=10, decimal_places=2)
    status = forms.CharField(max_length=50)