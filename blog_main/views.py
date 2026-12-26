from django.shortcuts import render
from blogs.models import Blog, Category

def home(request):
    category_list = Category.objects.all()
    featured_posts = Blog.objects.filter(is_featured=True, status = 'Published').order_by('updated_at')
    posts = Blog.objects.filter(is_featured = False, status = 'Published')
    
    context = {
        'category_list': category_list,
        'featured_posts': featured_posts,
        'posts': posts,
    }

    return render(request, 'home.html', context)