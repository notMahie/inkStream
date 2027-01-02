from .models import Category

def get_categories(request):
    category_list = Category.objects.all()
    return dict(category_list=category_list)