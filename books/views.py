from rest_framework import viewsets, filters
from.models import Book 
from.serializers import BookSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    filter_backends = [filters.OrderingFilter]

    ordering_fields = ['price',  'published_date',  'title']

    ordering = ['-published_date']

    