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
