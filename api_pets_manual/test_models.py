#!/usr/bin/env python3
"""
Script para testar se o arquivo models.py está sintaticamente correto
"""

import sys
import os

# Adicionar o diretório do projeto ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    # Tentar importar os modelos
    from pets.models import Especie, Raca, Animal, Cliente, Transacao, Documento, ImagensAnimal
    print("✅ Arquivo models.py está sintaticamente correto!")
    print("✅ Todos os modelos foram importados com sucesso:")
    print("   - Especie")
    print("   - Raca") 
    print("   - Animal")
    print("   - Cliente")
    print("   - Transacao")
    print("   - Documento")
    print("   - ImagensAnimal")
    
    # Verificar se os campos de arquivo estão corretos
    print("\n📁 Verificando campos de arquivo:")
    print(f"   - Documento.arquivo: {Documento._meta.get_field('arquivo')}")
    print(f"   - ImagensAnimal.imagem: {ImagensAnimal._meta.get_field('imagem')}")
    
except ImportError as e:
    print(f"❌ Erro de importação: {e}")
except SyntaxError as e:
    print(f"❌ Erro de sintaxe: {e}")
except Exception as e:
    print(f"❌ Erro inesperado: {e}")