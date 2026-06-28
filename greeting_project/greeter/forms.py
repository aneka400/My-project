from django import forms
from .models import UserName


class NameForm(forms.ModelForm):
    class Meta:
        model = UserName
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Введите ваше имя',
                'class': 'name-input',
                'autofocus': True,
                'maxlength': 150,
            })
        }
        labels = {
            'name': 'Ваше имя'
        }
        error_messages = {
            'name': {
                'required': 'Пожалуйста, введите ваше имя.',
                'max_length': 'Имя не должно превышать 150 символов.',
            }
        }

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if not name:
            raise forms.ValidationError('Имя не может быть пустым или состоять только из пробелов.')
        return name
