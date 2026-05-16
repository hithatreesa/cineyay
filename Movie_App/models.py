from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator,MaxValueValidator

# Create your models here.

class Movie_Model(models.Model):

    movie_name = models.CharField(max_length=150,null=False)

    m_languages =[
        ("Malayalam","Malayalam"),
        ("English","English"),
        ("Tamil","Tamil"),
        ("Hindi","Hindi")
    ]

    language = models.CharField(max_length=150,choices=m_languages)

    year = models.DateField()

    m_genres = [
        ("Drama","Drama"),
        ("Comedy","Comedy"),
        ("Action","Action"),
        ("Fantasy","Fantasy"),
        ("Horrer","Horrer"),
        ("Romance","Romance"),
        ("Thriller","Thriller"),
        ("Mystery","Mystery")
    ]

    genre = models.CharField(max_length=150,choices=m_genres)

    director = models.CharField(max_length=150)

    image  = models.ImageField(upload_to="media/",blank = True,null=True)
    
    def __str__(self):
        return self.movie_name

class Review_Model(models.Model):

    user_id = models.ForeignKey(User,on_delete=models.CASCADE)

    movie = models.ForeignKey(Movie_Model,on_delete=models.CASCADE)

    comment = models.TextField()

    created_date = models.DateTimeField(auto_now_add=True)

    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

    image = models.ImageField(upload_to='review/',blank=True,null=True)

    def __str__(self):
        return f"{self.comment}"


        



   





