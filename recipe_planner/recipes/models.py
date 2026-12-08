from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100, unique=True)

    unit = models.CharField(
        max_length=10,
        choices=[
            ("g", "Grami"),
            ("ml", "Mililitri"),
            ("gab", "Gabali"),
        ]
    )

    def __str__(self):
        return self.name


class Recipe(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.product.name} - {self.amount} {self.product.unit}"
