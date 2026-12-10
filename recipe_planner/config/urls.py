from django.contrib import admin
from django.urls import path
from recipes.views import home, products, delete_product, delete_recipe, shopping_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('products/', products, name='products'),
    path('products/delete/<int:product_id>/',
     delete_product, name='delete_product'),
    path('recipes/delete/<int:recipe_id>/',
     delete_recipe, name='delete_recipe'),
    path('shopping-list/', shopping_list, name='shopping_list'),
]