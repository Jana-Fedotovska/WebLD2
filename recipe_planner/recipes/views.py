from django.shortcuts import render, redirect
from .models import Product

def home(request):

    if request.method == "POST":
        recipe = request.POST.get("recipe")

        products = request.POST.getlist("product")
        amounts = request.POST.getlist("amount")
        units = request.POST.getlist("unit")

        print(recipe)
        print(products)
        print(amounts)
        print(units)

    return render(request, "index.html")


def products(request):

    error = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip().lower()
        unit = request.POST.get("unit")

        if not name or len(name) > 100:
            error = "Ievadi derīgu produkta nosaukumu."

        elif unit not in ["g", "ml", "gab"]:
            error = "Nederīga mērvienība."

        elif Product.objects.filter(name__iexact=name).exists():
            error = "Šāds produkts jau eksistē."

        else:
            Product.objects.create(
                name=name.capitalize(),
                unit=unit
            )

            return redirect("products")

    all_products = Product.objects.all().order_by("name")

    return render(request, "products.html", {
        "products": all_products,
        "error": error
    })

def delete_product(request, product_id):
    if request.method == "POST":
        Product.objects.filter(id=product_id).delete()

    return redirect("products")