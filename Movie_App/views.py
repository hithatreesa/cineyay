from django.shortcuts import render,redirect
from django.views.generic import View
from Movie_App.forms import Userform,Loginform,MovieForm,Review_Form
from Movie_App.models import User,Movie_Model,Review_Model
from django.contrib.auth import authenticate,login,logout

# Create your views here.

class LandingPage(View):

    def get(self,request):

        return render(request,"landingpage.html")

# url : lh:8000/Movie_App/Userregister/
# View = Userregister
# mathod = get,post

class Userregister(View):

    def get(self,request):

        form = Userform

        return render(request,"userregister.html",{"form":form})
    
    def post(self,request):

        form = Userform(request.POST)

        if form.is_valid():

            # print(form.cleaned_data)

            User.objects.create_user(**form.cleaned_data)

        form = Userform

        return redirect('login')
    
# url : lh:8000/Movie_Review/login/
# method : get,post
# view : Userlogin
    
class Userlogin(View):

    def get(self,request):

        form = Loginform

        return render(request,'login.html',{'form':form})
    
    def post(self,request):

        form = Loginform

        u_name = request.POST.get("username")

        p_word = request.POST.get("password")

        user_obj = authenticate(request,username = u_name,password = p_word)

        if user_obj:

            login(request,user_obj)

            form = Loginform

            return redirect("Welcome")
        
        else:

            return render(request,"userregister.html",{'form':form})
        
class Welcome_View(View):

    def get(self,request):

        data = Movie_Model.objects.all()

        return render(request,"Welcome.html",{"data":data})   
        
# url : lh/8000/Movies/
# mothod : get,post
# view = Movie_Details_View

class Movie_Details_View(View):

    def get(self,request):

        form = MovieForm

        return render(request,"Movie.html",{'form':form})
    
    def post(self,request):

        form = MovieForm(request.POST)

        if form.is_valid():

            Movie_Model.objects.create(**form.cleaned_data)

            return render(request,"Movie.html",{'form':form})

        else:

            form = MovieForm

            return render(request,"Movie.html",{'form':form})
        
# url : lh/8000/allmovies/
# method : get
# view :All_Movie

class All_Movie(View):

    def get(self,request):

        data = Movie_Model.objects.all()

        return render(request,"allmovie.html",{"data":data})


# url : lh/8000/Review/
# mothod : get,post
# view = Review_View

class Review_View(View):

    def get(self,request):

        form=Review_Form

        return render(request,"review.html",{'form':form})
    
    def post(self,request):

        form = Review_Form(request.POST)

        if form.is_valid():

            Review_Model.objects.create(**form.cleaned_data,user_id=request.user)

        form=Review_View

        return redirect("Welcome")
    
# url :lh/8000/Read/
# method : get
# view : ReadReviews

class ReadReviews(View):

    def get(self,request):

        data = Review_Model.objects.filter(user_id = request.user)

        return render(request,"allreview.html",{'data':data})
    
# url : lh/8000/DetailedView/
# method : get
# view : DetailedReviewmovie = Movie_Model.objects.get(id)

class ReviewDetailedView(View):

    def get(self,request,**kwargs):

        id = kwargs.get('pk')

        movie = Movie_Model.objects.get(id=id)

        review = Review_Model.objects.filter(movie_id = movie)

        return render(request,"reviewdetailed.html",{'movie':movie,'review':review})
    
# url : lh/8000/Update/
# method : get,post
# view : UpdateView

class UpdateView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        data = Review_Model.objects.get(id = id)

        form = Review_Form(instance=data)

        return render(request,"update.html",{'form':form})
    
    def post(self,request,**kwargs):

        id = kwargs.get("pk")

        data = Review_Model.objects.get(id = id)

        form = Review_Form(request.POST,instance=data)

        if form.is_valid():

            form.save()

        return redirect("Welcome")
    
# url : lh/8000/Delete/<int:pk>
# method : get,post
# view : DeleteView

class DeleteView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        data = Review_Model.objects.filter(id = id)

        data.delete()

        return redirect("Welcome")
    
class Signout(View):

    def get(self,request):

        logout(request)
        
        return redirect("landingpg")








    


            






            



        
