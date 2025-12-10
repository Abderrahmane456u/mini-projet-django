from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("ecommerce/", views.ecommerce, name="ecommerce"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("shop/", views.product_list, name="shop"),
    path("shop/<slug:slug>/", views.product_detail, name="product_detail"),
    path("cart/", views.cart_view, name="cart"),
    path("cart/add/<slug:slug>/", views.cart_add, name="cart_add"),
    path("cart/clear/", views.cart_clear, name="cart_clear"),
]