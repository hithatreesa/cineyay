"""
URL configuration for Movie_Review project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from Movie_App.views import Userregister,Userlogin,Movie_Details_View,Review_View,ReadReviews,Welcome_View,LandingPage,UpdateView,All_Movie,ReviewDetailedView,DeleteView,Signout


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',LandingPage.as_view(),name='landingpg'),
    path('Movie_Review/userregister/',Userregister.as_view()),
    path('Movie_Review/login/',Userlogin.as_view(),name='login'),
    path('Movie_Review/Welcome/',Welcome_View.as_view(),name="Welcome"),
    path('Movie_Review/Movies/',Movie_Details_View.as_view()),
    path('Movie_Review/AllMovie/',All_Movie.as_view()),
    path('Movie_Review/Review/',Review_View.as_view(),name="addreview"),
    path('Movie_Review/Read/',ReadReviews.as_view(),name=""),
    path('Movie_Review/Update/<int:pk>',UpdateView.as_view(),name='update'),
    path('Movie_Review/DetailedReview/<int:pk>',ReviewDetailedView.as_view(),name="Detailed_Review"),
    path('Movie_Review/Delete/<int:pk>',DeleteView.as_view(),name='delete'),
    path('Movie_Review/Logout/',Signout.as_view(),name='logout')
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)