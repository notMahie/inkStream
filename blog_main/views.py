from django.shortcuts import render
from blogs.models import Category

def home(request):
    category_list = Category.objects.all()

    context = {
        'category_list': category_list,
    }

    return render(request, 'home.html', context)