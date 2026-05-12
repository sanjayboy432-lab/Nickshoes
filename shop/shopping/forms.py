from django import forms
from .models import adding,crickets,foodballs,runnings,fashions,register

class shoesform(forms.ModelForm):
    class Meta:
        model = adding
        fields =['name','price','image']

class shoesformA(forms.ModelForm):
    class Meta:
        model = crickets
        fields =['name','price','image']

class shoesformB(forms.ModelForm):
    class Meta:
        model = foodballs
        fields =['name','price','image']

class shoesformC(forms.ModelForm):
    class Meta:
        model = runnings
        fields =['name','price','image']

class shoesformD(forms.ModelForm):
    class Meta:
        model = fashions
        fields =['name','price','image']


class registerformA(forms.ModelForm):
    class Meta:
        model = register
        fields = ['username','email','password','confirm_password']

        widgets = {
            'password': forms.PasswordInput(),
            'confirm_password': forms.PasswordInput()
        }

class loginformA(forms.Form):
    username=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput())


