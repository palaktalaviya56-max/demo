from django.shortcuts import render,redirect,get_object_or_404
from .models import Product
from .forms import ProductForm

# Create your views here.
def home(request):
    products = Product.objects.all()
    return render(request,'home.html',{"products":products})

def add_product(request):
    error = ""
    if request.method == 'POST':
        form = ProductForm(request.POST,request.FILES)
        if form.is_valid():
            image = request.FILES.get('image')
            if image and image.size > 5 * 1024 * 1024:
                error = "Image size must be less than 5MB"
            else:
             form.save()
             return redirect('home')
    else:
        form = ProductForm()
    return render(request,'add_product.html',{"form":form,"error":error})



echo "# demo" >> README.md
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/palaktalaviya56-max/demo.git
git push -u origin main