#!/usr/bin/env python3
"""
Script de exemplo para testar upload de arquivos na API de Pets
Execute este script após aplicar as migrações e iniciar o servidor Django
"""

import requests
import os

# Configurações da API
BASE_URL = "http://127.0.0.1:8000/api"

def criar_documento_exemplo():
    """Exemplo de como fazer upload de um documento"""
    
    # Criar um arquivo de exemplo
    exemplo_arquivo = "documento_exemplo.txt"
    with open(exemplo_arquivo, 'w') as f:
        f.write("Este é um documento de exemplo para teste de upload.")
    
    # Dados do documento
    data = {
        'nome_documento': 'Documento de Teste',
        'tipo_arquivo': 'txt',
        # id_animal, id_cliente, id_transacao são opcionais
    }
    
    # Arquivo para upload
    files = {
        'arquivo': open(exemplo_arquivo, 'rb')
    }
    
    try:
        response = requests.post(f"{BASE_URL}/documentos/", data=data, files=files)
        print(f"Status: {response.status_code}")
        print(f"Resposta: {response.json()}")
        
        if response.status_code == 201:
            print("✅ Documento criado com sucesso!")
        else:
            print("❌ Erro ao criar documento")
            
    except Exception as e:
        print(f"Erro na requisição: {e}")
    finally:
        files['arquivo'].close()
        # Limpar arquivo de exemplo
        if os.path.exists(exemplo_arquivo):
            os.remove(exemplo_arquivo)

def criar_imagem_exemplo():
    """Exemplo de como fazer upload de uma imagem"""
    
    # Você precisará ter uma imagem real para testar
    # Por exemplo: imagem_exemplo.jpg
    
    print("Para testar upload de imagens:")
    print("1. Coloque uma imagem chamada 'imagem_exemplo.jpg' nesta pasta")
    print("2. Descomente e execute o código abaixo")
    
    """
    if os.path.exists('imagem_exemplo.jpg'):
        data = {
            'id_animal': 1,  # ID de um animal existente
            'descricao': 'Foto do animal',
            'principal': True
        }
        
        files = {
            'imagem': open('imagem_exemplo.jpg', 'rb')
        }
        
        try:
            response = requests.post(f"{BASE_URL}/imagens-animal/", data=data, files=files)
            print(f"Status: {response.status_code}")
            print(f"Resposta: {response.json()}")
            
            if response.status_code == 201:
                print("✅ Imagem criada com sucesso!")
            else:
                print("❌ Erro ao criar imagem")
                
        except Exception as e:
            print(f"Erro na requisição: {e}")
        finally:
            files['imagem'].close()
    else:
        print("❌ Arquivo 'imagem_exemplo.jpg' não encontrado")
    """

if __name__ == "__main__":
    print("🚀 Testando upload de arquivos na API de Pets")
    print("=" * 50)
    
    print("\n📄 Testando upload de documento...")
    criar_documento_exemplo()
    
    print("\n🖼️ Testando upload de imagem...")
    criar_imagem_exemplo()
    
    print("\n✨ Teste concluído!")