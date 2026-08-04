from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import post

# Create your views here.
# def index(request):
#   return HttpResponse("<h1>Hello my name is Sanjina Shrestha</h1>")

def index(request):
  posts = post.objects.all()
  return render(request, 'blog/home.html', {'posts': posts})

def post_detail(request, slug):
  # post = post.ojects.get(slug=slug)
  post1 = get_object_or_404(post, slug = slug)
  return render(request, 'blog/post_detail.html', {'post': post1})
                
def about(request):
  return HttpResponse("<h1>I study at Texas</h1>")