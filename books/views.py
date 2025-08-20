#from rest_framework import generics, filters 
#from .models import Book 
#from .serializers import BookSerializer

#class BookListCreateView(generics.ListCreateAPIView):
#    queryset = Book.objects.all()
#    serializer_class = BookSerializer
  #  filter_backends = [filters.SearchFilter]
#    search_fields = ['titulo', 'autor']

#class BookRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
   # queryset = Book.objects.all()
    #serializer_class = BookSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer

@api_view(['GET', 'POST'])
def book_list_create(request):
    if request.method == 'GET':
        query = request.GET.get('q', '')
        if query:
            books = Book.objects.filter(titulo__icontains=query) | Book.objects.filter(autor__icontains=query)
        else:
            books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
