from typing import override
from django.db import models
from smart_selects.db_fields import ChainedForeignKey
import re

class Especie(models.Model):
    nome_especie = models.CharField(max_length=100)
    def __str__(self) -> str:
        return self.nome_especie

class Raca(models.Model):
    id_especie = models.ForeignKey(Especie, on_delete=models.CASCADE)
    nome_raca = models.CharField(max_length=100)
    def __str__(self) -> str:
        return self.nome_raca

class Animal(models.Model):
    nome = models.CharField(max_length=200)
    id_especie = models.ForeignKey(Especie, on_delete=models.CASCADE)
    id_raca = ChainedForeignKey(Raca, 
            chained_field="id_especie", 
            chained_model_field="id_especie", 
            show_all=False, 
            auto_choose=True, 
            on_delete=models.CASCADE)
    data_nascimento = models.DateField(null=True, blank=True)
    sexo = models.CharField(max_length=10, choices=[('M', 'Macho'), ('F', 'Femea')], null=True, blank=True)
    cor_pelagem = models.CharField(max_length=100, null=True, blank=True)
    codigo_registro = models.CharField(max_length=20, unique=True)
    data_chegada = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=50, 
            choices=[
                ('Disponivel', 'Disponivel'), 
                ('Adotado', 'Adotado'), 
                ('Em tratamento', 'Em tratamento'), 
                ('Reservado', 'Reservado')], 
            default='Disponivel')
    valor_venda = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    observacoes_saude = models.TextField(null=True, blank=True)
    descricao = models.TextField(null=True, blank=True)
    def nome_fix(self,nome):
        _ = re.sub(r'\s{2,}',' ',nome)
        return _.strip().title()
    def save(self, *args, **kwargs):
        novo_nome = self.nome_fix(self.nome)
        self.nome = novo_nome
        super().save(*args, **kwargs)
    def __str__(self) -> str:
        return f'{self.nome}\t{self.id_especie}\t{self.id_raca}\t{self.sexo}\t{self.cor_pelagem}\t{self.status}'

class Cliente(models.Model):
    nome_completo = models.CharField(max_length=255)
    cpf = models.CharField(max_length=11, unique=True)
    rg = models.CharField(max_length=20, unique=True)
    telefone = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True)
    endereco = models.CharField(max_length=255)
    def __str__(self) -> str:
        return f'{self.nome_completo}\t{self.cpf}'

class Transacao(models.Model):
    id_animal = models.ForeignKey(Animal, on_delete=models.CASCADE)
    id_cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    tipo_transacao = models.CharField(max_length=50, choices=[('Venda', 'Venda'), ('Doacao', 'Doacao')],null=False,blank=False)
    data_transacao = models.DateTimeField(auto_now_add=True)
    valor_final = models.DecimalField(max_digits=10, decimal_places=2)
    observacoes = models.TextField(null=True, blank=True)
    @override
    def __str__(self) -> str:
        return f'{self.id_animal}\t{self.id_cliente}\t{self.tipo_transacao}\t{self.data_transacao}\t{self.valor_final}'

class Documento(models.Model):
    id_animal = models.ForeignKey('Animal', on_delete=models.CASCADE, null=True, blank=True)
    id_cliente = models.ForeignKey('Cliente', on_delete=models.CASCADE, null=True, blank=True)
    id_transacao = models.ForeignKey('Transacao', on_delete=models.CASCADE, null=True, blank=True)
    nome_documento = models.CharField(max_length=255)
    arquivo = models.FileField(upload_to='documentos/', null=True, blank=True)
    tipo_arquivo = models.CharField(max_length=10, null=True, blank=True)
    data_upload = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.nome_documento} - {self.arquivo.name if self.arquivo else "Sem arquivo"}'


class ImagensAnimal(models.Model):
    id_animal = models.ForeignKey('Animal', on_delete=models.CASCADE)
    imagem = models.ImageField(upload_to='imagens_animais/', null=False)
    descricao = models.CharField(max_length=100, null=True, blank=True)
    principal = models.BooleanField(default=False)
    
    def __str__(self):
        return f'Imagem de {self.id_animal.nome} - {self.descricao or "Sem descrição"}' 



modelos = [Especie, Raca, Animal, Cliente, Transacao, Documento, ImagensAnimal]