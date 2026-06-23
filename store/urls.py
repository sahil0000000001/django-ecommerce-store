from django.urls import path
from . import views

urlpatterns = [
    
    path("", views.home, name = "Home" ),
    path ("cart",views.cart, name = "cart"),
    path("add-to-cart/<int:id>",views.add_to_cart, name = "add_to_cart"),
    path("increase/<int:id>",views.increase_quantity,name = "increase_quantity"),
    path("decrease/<int:id>",views.decrease_quantity,name="decrease_quantity"),
    path("remove/<int:id>", views.remove_item,name = "remove_item"),
    path("category/<slug:slug>", views.category_page,name="category_page"),
    path("search/",views.search_item,name = "search"),
    path("<slug:slug>", views.product_detail,name = "product-detail"),
    path("register/", views.register, name = "register"),
    path("login/", views.login_user, name = "login"),
    path("logout/", views.logout_user, name = "logout")
]