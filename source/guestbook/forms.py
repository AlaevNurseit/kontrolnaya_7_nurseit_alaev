from django import forms
from guestbook.models import Guestbook


class GuestbookForm(forms.ModelForm):
    autor_name = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}), required=True, label="Имя автора")
    autor_email = forms.EmailField(widget=forms.EmailInput(attrs={"class": "form-control"}), required=True, label="Email автора")
    text = forms.CharField(widget=forms.Textarea(attrs={"class": "form-control", "rows": "5"}), required=True, label="Текст записи")
    # status = forms.ChoiceField(choices=Guestbook.STATUS_CHOICES, widget=forms.Select(attrs={"class": "form-select"}), required=True, label="Статус")

    class Meta:
        model = Guestbook
        fields = ('autor_name', 'autor_email', 'text')