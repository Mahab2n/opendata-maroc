from django.contrib import admin
from .models import Source, Region, Indicator, DataPoint

admin.site.register([Source, Region, Indicator, DataPoint])