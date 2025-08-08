from rest_framework import viewsets, parsers
from .models import Animal, Especie, Raca, Cliente, Transacao, Documento, ImagensAnimal
from .serializers import (
    AnimalSerializer, EspecieSerializer, RacaSerializer, ClienteSerializer,
    TransacaoSerializer, DocumentoSerializer, ImagemAnimalSerializer
)

class AnimalViewSet(viewsets.ModelViewSet):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer

class EspecieViewSet(viewsets.ModelViewSet):
    queryset = Especie.objects.all()
    serializer_class = EspecieSerializer

class RacaViewSet(viewsets.ModelViewSet):
    queryset = Raca.objects.all()
    serializer_class = RacaSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class TransacaoViewSet(viewsets.ModelViewSet):
    queryset = Transacao.objects.all()
    serializer_class = TransacaoSerializer

# As views para upload de arquivos precisam dos 'parsers'
class DocumentoViewSet(viewsets.ModelViewSet):
    queryset = Documento.objects.all()
    serializer_class = DocumentoSerializer
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]

class ImagemAnimalViewSet(viewsets.ModelViewSet):
    queryset = ImagensAnimal.objects.all()
    serializer_class = ImagemAnimalSerializer
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]