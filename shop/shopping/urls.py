from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.index, name='index'),
    path('cricket/', views.cricket, name='cricket'),
    path('football/', views.football, name='football'),
    path('running/', views.running, name='running'),
    path('fashion/', views.fashion, name='fashion'),
    path('admin1/', views.admin1, name='admin1'),
    path('search/', views.search_view, name='search'),
    path("", views.registerform, name="registerform"),
    path("loginform/", views.loginform, name="loginform"),
    path('logout/',views.logout,name='logout'),
    path('about/',views.about,name='about'),

    

    path('addstock/', views.addstock, name='addstock'),
    path('cricketstock/', views.cricketstock, name='cricketstock'),
    path('foodballstock/', views.foodballstock, name='foodballstock'),
    path('runningstock/', views.runningstock, name='runningstock'),
    path('fashionstock/', views.fashionstock, name='fashionstock'),
    
    path('stocktable/', views.stocktable, name='stocktable'),
    path('cricketstocktable/', views.cricketstocktable, name='cricketstocktable'),
    path('foodballstocktable/', views.foodballstocktable, name='foodballstocktable'),
    path('runningstocktable/', views.runningstocktable, name='runningstocktable'),
    path('fashionstocktable/', views.fashionstocktable, name='fashionstocktable'),
    path('registertable/', views.registertable, name='registertable'),

    path('update/<int:id>/', views.update, name='update'),
    path('delete/<int:id>/', views.delete, name='delete'),

    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_page, name='cart'),
    path('remove-cart/<int:id>/', views.remove_cart, name='remove_cart'),


]