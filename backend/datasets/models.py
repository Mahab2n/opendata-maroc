from django.db import models


class Source(models.Model):
    name = models.CharField(max_length=200)
    url = models.URLField(blank=True)
    license = models.CharField(max_length=100, blank=True)
    last_fetched = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name


class Region(models.Model):
    class Level(models.TextChoices):
        COUNTRY = "country", "Pays"
        REGION = "region", "Région"
        PROVINCE = "province", "Province"
        CITY = "city", "Ville"

    code = models.CharField(max_length=20, unique=True)
    name_fr = models.CharField(max_length=150)
    name_ar = models.CharField(max_length=150, blank=True)
    level = models.CharField(max_length=10, choices=Level.choices)
    parent = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="children"
    )

    def __str__(self):
        return self.name_fr


class Indicator(models.Model):
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    unit = models.CharField(max_length=50, blank=True)
    category = models.CharField(max_length=100, blank=True)
    source = models.ForeignKey(Source, on_delete=models.PROTECT, related_name="indicators")

    def __str__(self):
        return self.name


class DataPoint(models.Model):
    indicator = models.ForeignKey(Indicator, on_delete=models.CASCADE, related_name="points")
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name="points")
    date = models.DateField()
    value = models.FloatField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["indicator", "region", "date"], name="unique_point"
            )
        ]
        ordering = ["date"]

    def __str__(self):
        return f"{self.indicator} - {self.region} - {self.date}: {self.value}"