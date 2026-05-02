from django import forms
from django.core.validators import ValidationError

from .models import Ads,Category,Comment



class AdsForm(forms.ModelForm):
    class Meta:
        model=Ads
        fields='__all__'

        widgets={
            'name':forms.TextInput(attrs={
                'class':'form-control'
            }),
            'description':forms.Textarea(attrs={
                'class':'form-control',
                'rows':5,
            }),
            'image':forms.FileInput(attrs={
                'class':'form-control'
            }),
            'category':forms.Select(attrs={
                'class':'form-select'
            })
        }



    def clean_description(self):
        description=self.cleaned_data.get('description')
        if len(description)<=0:
            raise ValidationError('narx noldan katta bolishi kerak')
        return description


    def clean_name(self):
        name=self.cleaned_data.get('name')
        if not name.islower():
            raise ValidationError('katta harf bolioshi kerak')
        return name


class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=('text',)
