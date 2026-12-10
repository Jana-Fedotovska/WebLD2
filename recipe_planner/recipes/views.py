from django.shortcuts import render, redirect
from .models import Product, Recipe, Ingredient
from decimal import Decimal, InvalidOperation
from django.db import transaction


def home(request):

    error = ""

    if request.method == "POST":

        recipe_name = request.POST.get("recipe", "").strip()
        products = request.POST.getlist("product")
        amounts = request.POST.getlist("amount")

        print("Receptes nosaukums:", recipe_name)
        print("Produktu ID:", products)
        print("Daudzumi:", amounts)

        try:
            if not recipe_name or len(recipe_name) > 100:
                raise ValueError("Nederīgs receptes nosaukums.")

            if not products or len(products) != len(amounts):
                raise ValueError("Nederīgas sastāvdaļas.")

            with transaction.atomic():

                recipe = Recipe.objects.create(name=recipe_name)

                for product_id, amount in zip(products, amounts):

                    product = Product.objects.get(id=product_id)
                    quantity = Decimal(amount)

                    if (
                        not quantity.is_finite()
                        or quantity <= 0
                        or quantity > Decimal("99999999.99")
                        or quantity != quantity.quantize(Decimal("0.01"))
                    ):
                        raise ValueError("Nederīgs daudzums.")

                    Ingredient.objects.create(
                        recipe=recipe,
                        product=product,
                        amount=quantity
                    )

            print("Recepte veiksmīgi saglabāta!")
            return redirect("home")

        except (ValueError, InvalidOperation, Product.DoesNotExist) as e:
            error = str(e)
            print("Kļūda:", error)

    all_products = Product.objects.all().order_by("name")
    all_recipes = Recipe.objects.all()

    return render(request, "index.html", {
        "products": all_products,
        "recipes": all_recipes,
        "error": error
    })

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

def delete_recipe(request, recipe_id):

    if request.method == "POST":
        Recipe.objects.filter(id=recipe_id).delete()

    return redirect("home")


def shopping_list(request):

    all_recipes = Recipe.objects.all()
    shopping = {}
    selected_recipes = []

    if request.method == "POST":

        selected_recipes = request.POST.getlist(
            "selected_recipes"
        )

        ingredients = Ingredient.objects.filter(
            recipe_id__in=selected_recipes
        )

        for ingredient in ingredients:

            product = ingredient.product
            product_id = product.id

            if product_id in shopping:

                shopping[product_id]["amount"] += ingredient.amount

            else:

                shopping[product_id] = {
                    "name": product.name,
                    "amount": ingredient.amount,
                    "unit": product.unit
                }

    return render(request, "shopping_list.html", {
        "recipes": all_recipes,
        "shopping": shopping.values(),
        "selected_recipes": selected_recipes
    })
