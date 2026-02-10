from rest_framework.generics import ListCreateAPIView
from .serializer import Salom1Serializer, Salom2Serializer, Salom3Serializer, Salom4Serializer, Salom5Serializer
from .models import Salom1, Salom2, Salom3, Salom4, Salom5
# Create your views here.

class Salom1View(ListCreateAPIView):
    serializer_class = Salom1Serializer
    queryset = Salom1.objects.all()

class Salom2View(ListCreateAPIView):
    serializer_class = Salom2Serializer
    queryset = Salom2

class Salom3View(ListCreateAPIView):
    serializer_class = Salom3Serializer
    queryset = Salom3

class Salom4View(ListCreateAPIView):
    serializer_class = Salom4Serializer
    queryset = Salom4

class Salom5View(ListCreateAPIView):
    serializer_class = Salom5Serializer
    queryset = Salom5