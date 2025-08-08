from rest_framework import serializers
from .models import Animal, Especie, Raca, Cliente, Transacao, Documento, ImagensAnimal

class EspecieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Especie
        fields = '__all__'  # '__all__' significa: inclua todos os campos do modelo.

class RacaSerializer(serializers.ModelSerializer):
    nome_especie = serializers.SerializerMethodField()
    class Meta:
        model = Raca
        fields = '__all__'
    def get_nome_especie(self, obj):
        return obj.id_especie.nome_especie if obj.id_especie else None





class AnimalSerializer(serializers.ModelSerializer):
    # Para mostrar o nome da espécie e da raça, em vez de só o ID
    especie = serializers.StringRelatedField()
    raca = serializers.StringRelatedField()
    
    class Meta:
        model = Animal
        fields = '__all__'

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

class TransacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transacao
        fields = '__all__'

class DocumentoSerializer(serializers.ModelSerializer):
    arquivo_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Documento
        fields = '__all__'
    
    def get_arquivo_url(self, obj):
        if obj.arquivo:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.arquivo.url)
            return obj.arquivo.url
        return None

class ImagemAnimalSerializer(serializers.ModelSerializer):
    imagem_url = serializers.SerializerMethodField()
    
    class Meta:
        model = ImagensAnimal
        fields = '__all__'
    
    def get_imagem_url(self, obj):
        if obj.imagem:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.imagem.url)
            return obj.imagem.url
        return None