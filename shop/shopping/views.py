from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import adding,crickets,foodballs,runnings,fashions,register
from .forms import shoesform,shoesformA,shoesformB,shoesformC,shoesformD,registerformA,loginformA

# HOME PAGE
def index(request):
    shoes = adding.objects.all()
    return render(request, 'index.html', {"shoes": shoes})

def cricket(request):
    shoes = crickets.objects.all()
    return render(request, 'cricket.html',{"shoes": shoes})

def football(request):
    shoes = foodballs.objects.all()
    return render(request, 'football.html',{"shoes": shoes})

def running(request):
    shoes = runnings.objects.all()
    return render(request, 'running.html',{"shoes": shoes})

def fashion(request):
    shoes = fashions.objects.all()
    return render(request, 'fashion.html',{"shoes": shoes})

def admin1(request):
    if not request.session.get('is_admin'):
        return redirect('index.html')

    return render(request, 'admin.html')

def about(request):
    return render(request, 'about.html')

# SEARCH--------------------------
def search_view(request):
    query = request.GET.get("q", "")

    shoes = []

    if query:
        shoes += list(adding.objects.filter(name__icontains=query))
        shoes += list(crickets.objects.filter(name__icontains=query))
        shoes += list(foodballs.objects.filter(name__icontains=query))
        shoes += list(runnings.objects.filter(name__icontains=query))
        shoes += list(fashions.objects.filter(name__icontains=query))

    context = {
        "query": query,
        "shoes": shoes
    }

    return render(request, "search.html", context)

# ADD TO CART-------------------
def add_to_cart(request, id):

    product = None

    for model in [adding, crickets, foodballs, runnings, fashions]:
        try:
            product = model.objects.get(id=id)
            break
        except:
            pass

    if product:
        cart = request.session.get('cart', {})

        if str(id) in cart:
            cart[str(id)]['quantity'] += 1
        else:
            cart[str(id)] = {
                'name': product.name,
                'price': float(product.price),
                'image': product.image.url,
                'quantity': 1
            }

        request.session['cart'] = cart

    return redirect(request.META.get('HTTP_REFERER'))

# CART PAGE VIEWS------------------
def cart_page(request):

    cart = request.session.get('cart', {})

    total = 0
    for item in cart.values():
        total += float(item['price']) * item['quantity']

    return render(request, "cart.html", {
        "cart": cart,
        "total": total
    })

# REMOVE CART ITEM-----------------------------
def remove_cart(request, id):

    cart = request.session.get('cart', {})

    if str(id) in cart:
        del cart[str(id)]

    request.session['cart'] = cart

    return redirect('cart')

def cart_count(request):
    cart = request.session.get('cart', {})
    count = sum(item['quantity'] for item in cart.values())
    return {'cart_count': count}

# REGISTERFORM------------------------
def registerform(request):
    msg = ""

    if request.method == "POST":
        form = registerformA(request.POST)
        email = request.POST.get("email")

        if register.objects.filter(email=email).exists():
            msg = "Email already exists"
        elif form.is_valid():
            form.save()
            return redirect("loginform")
        else:
            msg = "Please enter valid details."
    else:
        form = registerformA()

    return render(request, "registerform.html", {"form": form, "msg": msg})

# LOGINFORM------------------------------------
def loginform(request):
    msg = ""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = register.objects.get(username=username, password=password)

            request.session['username'] = user.username

            if user.username == "sanjay":
                request.session['is_admin'] = True
                return redirect("index")
            else:
                request.session['is_admin'] = False
                return redirect("index")

        except register.DoesNotExist:
            msg = "Invalid username or password"

    return render(request, "loginform.html", {"msg": msg})
# LOGOUT-------------------
def logout(request):
    request.session.flush()

    response =redirect("loginform")

    response.delete_cookie("username")

    return response

# REGISTERTABLE-----------------------------
def registertable(request):
    users = register.objects.all()
    return render(request, "registertable.html", {"users": users})


# INDEX STOCK--------------------------------

# CREATE
def addstock(request):
    if request.method == "POST":
        form = shoesform(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = shoesform()

    return render(request, 'addstock.html', {"form": form})

# READ (Stock Table)
def stocktable(request):
    shoes = adding.objects.all()
    return render(request, 'stocktable.html', {'shoes': shoes})

# UPDATE
def update(request, id):
    shoe = get_object_or_404(adding, id=id)

    if request.method == "POST":
        form = shoesform(request.POST, request.FILES, instance=shoe)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = shoesform(instance=shoe)

    return render(request, "update.html", {"form": form})

# DELETE
def delete(request, id):
    shoe = get_object_or_404(adding, id=id)
    shoe.delete()
    return redirect('index')


#CRICKET STOCK --------------------------------------------

#CREATE
def cricketstock(request):
    if request.method == "POST":
        form = shoesformA(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('cricket')
    else:
        form = shoesformA()

    return render(request, 'cricketstock.html', {"form": form})

# READ ( cricketStock Table)
def cricketstocktable(request):
    shoes = crickets.objects.all()
    return render(request, 'cricketstocktable.html', {'shoes': shoes})

# UPDATE
def update(request, id):
    shoe = get_object_or_404(crickets, id=id)


    if request.method == "POST":
        form = shoesformA(request.POST, request.FILES, instance=shoe)
        if form.is_valid():
            form.save()
            return redirect('cricket')
    else:
        form = shoesformA(instance=shoe)


    return render(request, "update.html", {"form": form})

# DELETE
def delete(request, id):
    shoe = get_object_or_404(crickets, id=id)
    shoe.delete()
    return redirect('cricket')

#FOODBALL STOCK --------------------------------------------

#CREATE
def foodballstock(request):
    if request.method == "POST":
        form = shoesformB(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('football')
    else:
        form = shoesformB()

    return render(request, 'foodballstock.html', {"form": form})

# READ ( foodballStock Table)
def foodballstocktable(request):
    shoes = foodballs.objects.all()
    return render(request, 'foodballstocktable.html', {'shoes': shoes})

# UPDATE
def update(request, id):
    shoe = get_object_or_404(foodballs, id=id)


    if request.method == "POST":
        form = shoesformB(request.POST, request.FILES, instance=shoe)
        if form.is_valid():
            form.save()
            return redirect('football')
    else:
        form = shoesformB(instance=shoe)


    return render(request, "update.html", {"form": form})

# DELETE
def delete(request, id):
    shoe = get_object_or_404(foodballs, id=id)
    shoe.delete()
    return redirect('football')


# RUNNING STOCK --------------------------------------------

#CREATE
def runningstock(request):
    if request.method == "POST":
        form = shoesformC(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('running')
    else:
        form = shoesformC()

    return render(request, 'runningstock.html', {"form": form})

# READ ( runningStock Table)
def runningstocktable(request):
    shoes = runnings.objects.all()
    return render(request, 'runningstocktable.html', {'shoes': shoes})

# UPDATE
def update(request, id):
    shoe = get_object_or_404(runnings, id=id)


    if request.method == "POST":
        form = shoesformC(request.POST, request.FILES, instance=shoe)
        if form.is_valid():
            form.save()
            return redirect('running')
    else:
        form = shoesformC(instance=shoe)


    return render(request, "update.html", {"form": form})

# DELETE
def delete(request, id):
    shoe = get_object_or_404(runnings, id=id)
    shoe.delete()
    return redirect('running')

# FASHION STOCK --------------------------------------------

#CREATE
def fashionstock(request):
    if request.method == "POST":
        form = shoesformD(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('fashion')
    else:
        form = shoesformD()

    return render(request, 'fashionstock.html', {"form": form})

# READ ( fashionStock Table)
def fashionstocktable(request):
    shoes = fashions.objects.all()
    return render(request, 'fashionstocktable.html', {'shoes': shoes})

# UPDATE
def update(request, id):
    shoe = get_object_or_404(fashions, id=id)


    if request.method == "POST":
        form = shoesformD(request.POST, request.FILES, instance=shoe)
        if form.is_valid():
            form.save()
            return redirect('fashion')
    else:
        form = shoesformD(instance=shoe)


    return render(request, "update.html", {"form": form})

# DELETE
def delete(request, id):
    shoe = get_object_or_404(fashions, id=id)
    shoe.delete()
    return redirect('fashion')

