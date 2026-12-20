from rest_framework import viewsets

from datasets.models import DataPoint, Indicator, Region, Source

from .filters import DataPointFilter
from .serializers import (
    DataPointSerializer,
    IndicatorSerializer,
    RegionSerializer,
    SourceSerializer,
)


class SourceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Source.objects.all()
    serializer_class = SourceSerializer


class RegionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Region.objects.all().order_by("code")
    serializer_class = RegionSerializer
    lookup_field = "code"
    filterset_fields = ["level"]


class IndicatorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Indicator.objects.select_related("source")
    serializer_class = IndicatorSerializer
    lookup_field = "code"
    filterset_fields = ["category"]


class DataPointViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DataPoint.objects.select_related("region", "indicator")
    serializer_class = DataPointSerializer
    filterset_class = DataPointFilter