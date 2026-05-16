from django import forms

from Movie_App.models import User,Movie_Model,Review_Model

class Userform(forms.ModelForm):

    class Meta:

        model = User

        fields = ["username","first_name","last_name","email","password"]

        widgets = {
            "username":forms.TextInput(attrs={"class":"form-control"}),
            "first_name":forms.TextInput(attrs={"class":"form-control"}),
            "last_name":forms.TextInput(attrs={"class":"form-control"}),
            "email":forms.EmailInput(attrs={"class":"form-control"}),
            "password":forms.PasswordInput(attrs={"class":"form-control"})
        }
        help_texts = {
            "username": ""
        }

class Loginform(forms.Form):

    username = forms.CharField(max_length=150,widget=forms.TextInput(attrs={"class":"form-control","placeholder":"Enter the username:"}))

    password = forms.CharField(max_length=150,widget=forms.PasswordInput(attrs={"class":"form-control","placeholder":"Enter the password:"}))

class MovieForm(forms.ModelForm):

    class Meta:

        model = Movie_Model

        fields = ["movie_name","language","year","genre","director"]

        widgets = {
            "movie_name":forms.TextInput(attrs={"class":"form-control","placeholder":"Enter the name of movie:"}),
            "language":forms.Select(attrs={"class":"form-control","placeholder":"Enter the language of movie:"}),
            "year":forms.DateInput(attrs={"class":"form-control","placeholder":"Enter the released of movie:"}),
            "genre":forms.Select(attrs={"class":"form-control","placeholder":"Enter the genre:"}),
            "director":forms.TextInput(attrs={"class":"form-control","placeholder":"Enter the director name:"})
        }

class Review_Form(forms.ModelForm):

    class Meta:

        model = Review_Model

        fields = ["movie","comment","rating","image"]

        widgets = {
            'movie':forms.Select(attrs={"class":"form-control","id":"movie-select"}),
            'comment':forms.Textarea(attrs={"class":"form-control","placeholder":"Enter your comments"}),
            'rating':forms.Select(choices=[(1,1),(2,2),(3,3),(4,4),(5,5)],attrs={"class":"form-control"})
        }

    