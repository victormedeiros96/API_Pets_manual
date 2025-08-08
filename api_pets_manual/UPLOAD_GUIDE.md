# Guia de Upload de Arquivos - API Pets

## Alterações Realizadas

### 1. Modelos Corrigidos
- **Documento**: Campo `caminho_arquivo` substituído por `arquivo` (FileField)
- **ImagensAnimal**: Campo `caminho_imagem` substituído por `imagem` (ImageField)

### 2. Configurações Adicionadas
- URLs configuradas para servir arquivos de mídia em desenvolvimento
- Pillow adicionado às dependências (necessário para ImageField)
- Pastas de mídia criadas: `media/documentos/` e `media/imagens_animais/`

### 3. Serializers Melhorados
- Adicionados campos `arquivo_url` e `imagem_url` para retornar URLs completas dos arquivos
- URLs absolutas são geradas automaticamente

## Como Usar

### 1. Instalar Dependências
```bash
cd api_pets_manual
pip install pillow  # ou poetry install se usando Poetry
```

### 2. Aplicar Migrações
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Iniciar Servidor
```bash
python manage.py runserver
```

## Endpoints de Upload

### Upload de Documento
**POST** `/api/documentos/`

**Content-Type**: `multipart/form-data`

**Campos**:
- `arquivo`: Arquivo a ser enviado
- `nome_documento`: Nome do documento (obrigatório)
- `tipo_arquivo`: Tipo do arquivo (opcional)
- `id_animal`: ID do animal relacionado (opcional)
- `id_cliente`: ID do cliente relacionado (opcional)
- `id_transacao`: ID da transação relacionada (opcional)

**Exemplo com curl**:
```bash
curl -X POST http://127.0.0.1:8000/api/documentos/ \
  -F "arquivo=@/caminho/para/documento.pdf" \
  -F "nome_documento=Carteira de Vacinação" \
  -F "tipo_arquivo=pdf" \
  -F "id_animal=1"
```

### Upload de Imagem de Animal
**POST** `/api/imagens-animal/`

**Content-Type**: `multipart/form-data`

**Campos**:
- `imagem`: Arquivo de imagem a ser enviado (obrigatório)
- `id_animal`: ID do animal (obrigatório)
- `descricao`: Descrição da imagem (opcional)
- `principal`: Se é a imagem principal (boolean, opcional)

**Exemplo com curl**:
```bash
curl -X POST http://127.0.0.1:8000/api/imagens-animal/ \
  -F "imagem=@/caminho/para/foto.jpg" \
  -F "id_animal=1" \
  -F "descricao=Foto frontal do animal" \
  -F "principal=true"
```

## Exemplo com JavaScript/Fetch

### Upload de Documento
```javascript
const formData = new FormData();
formData.append('arquivo', fileInput.files[0]);
formData.append('nome_documento', 'Documento Teste');
formData.append('id_animal', '1');

fetch('http://127.0.0.1:8000/api/documentos/', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

### Upload de Imagem
```javascript
const formData = new FormData();
formData.append('imagem', imageInput.files[0]);
formData.append('id_animal', '1');
formData.append('descricao', 'Foto do animal');
formData.append('principal', 'true');

fetch('http://127.0.0.1:8000/api/imagens-animal/', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

## Estrutura de Resposta

### Documento
```json
{
    "id": 1,
    "nome_documento": "Carteira de Vacinação",
    "arquivo": "/media/documentos/carteira_vacina.pdf",
    "arquivo_url": "http://127.0.0.1:8000/media/documentos/carteira_vacina.pdf",
    "tipo_arquivo": "pdf",
    "data_upload": "2024-01-15T10:30:00Z",
    "id_animal": 1,
    "id_cliente": null,
    "id_transacao": null
}
```

### Imagem
```json
{
    "id": 1,
    "imagem": "/media/imagens_animais/foto_animal.jpg",
    "imagem_url": "http://127.0.0.1:8000/media/imagens_animais/foto_animal.jpg",
    "descricao": "Foto frontal do animal",
    "principal": true,
    "id_animal": 1
}
```

## Configurações de Produção

Para produção, você precisará:

1. **Configurar um servidor de arquivos estáticos** (nginx, Apache, ou serviço de cloud como AWS S3)
2. **Atualizar MEDIA_ROOT e MEDIA_URL** no settings.py
3. **Configurar permissões adequadas** para a pasta de mídia
4. **Implementar validações de segurança** para tipos de arquivo permitidos

## Teste Rápido

Execute o script de exemplo:
```bash
python exemplo_upload.py
```

## Problemas Comuns

### 1. Erro "Pillow not installed"
```bash
pip install pillow
```

### 2. Arquivos não aparecem
- Verifique se `DEBUG = True` no settings.py
- Verifique se as URLs de mídia estão configuradas no urls.py principal

### 3. Erro de permissão
- Verifique se a pasta `media/` tem permissões de escrita
- No Linux/Mac: `chmod 755 media/`

### 4. Arquivo muito grande
- Configure `FILE_UPLOAD_MAX_MEMORY_SIZE` e `DATA_UPLOAD_MAX_MEMORY_SIZE` no settings.py se necessário