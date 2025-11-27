from django.urls import path
from electroapp import views
urlpatterns = [
    path('',views.home,name='my_home'),
    path('shop/',views.shop,name='my_shop'),
    path('single/',views.single,name='my_single'),
    path('bestseller/',views.bestseller,name='my_bestseller'),
    path('cart/',views.cart,name='my_cart'),
    path('contact/',views.contact,name='my_contact'),
    path('cheackout/',views.cheackout,name='my_cheackout'),


]