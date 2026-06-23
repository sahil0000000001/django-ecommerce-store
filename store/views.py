from django.shortcuts import render , get_object_or_404, redirect
from .models import Product , Category
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth import logout 
from django.contrib.auth.decorators import login_required

# Create your views here.


def home(request):
    products = Product.objects.all()
    return render(request, "store/index.html", {"products": products} )


def product_detail(request,slug):

    product = get_object_or_404(Product, slug = slug)

    return render(request, "store/product_details.html", {"product": product})

def category_page(request,slug):
    category = get_object_or_404(Category, slug = slug)

    products = Product.objects.filter(category= category)

    return render(request, "store/categories.html",{ "category": category,"products": products })
@login_required
def cart(request):
    cart = request.session.get("cart")
    if cart is None:
        cart = {}
    cart_items=[]

    total = 0

    for id , quantity in cart.items():
        product = Product.objects.get(id=id)

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append({"product":product,"subtotal":subtotal,"quantity": quantity})
    return render(request,"store/cart.html",{"cart_items": cart_items,"total":total})


def add_to_cart(request, id):
    cart = request.session.get("cart")
    if cart is None:
        cart={}
    if str(id) in cart:
        cart[str(id)] +=1
    else :
        cart[str(id)]= 1
    request.session["cart"]= cart
    return redirect("cart")

def increase_quantity(request,id):
    cart = request.session.get("cart")
    if str(id) in cart:
        cart[str(id)]+=1
    request.session["cart"]= cart
    return redirect("cart")

def decrease_quantity(request,id):
    cart = request.session.get("cart")
    if str(id) in cart:
        cart[str(id)] -=1
        if cart[str(id)] == 0:
            del cart[str(id)]
        request.session["cart"] = cart
        return redirect("cart")
def remove_item(request,id):
    cart = request.session.get("cart")
    if str(id) in cart:
        del cart[str(id)]
    request.session["cart"] = cart
    return redirect("cart")

def search_item(request):
    query = request.GET.get("q")
    products = Product.objects.filter(title__icontains = query)

    return render(request, "store/search.html",{"query" :query, "products": products})


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = UserCreationForm()
    return render(request,"store/register.html",{"form" : form})

def login_user(request):
    if request.method == "POST":
        form = AuthenticationForm(data= request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect("/")
    else:
        form = AuthenticationForm()

    return render(request,"store/login.html", {"form":form})


def logout_user(request):
    logout(request)
    return redirect("/")
    
