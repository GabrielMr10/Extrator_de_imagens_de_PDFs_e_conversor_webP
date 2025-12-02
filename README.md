# PDF Image Extractor

Script Python para extrair imagens de arquivos PDF e convertê-las para o formato WebP com compressão otimizada.

## Funcionalidades

- Extrai todas as imagens de um arquivo PDF
- Converte automaticamente para formato WebP
- Mantém qualidade de imagem (quality=85)
- Nomeia arquivos de forma organizada (`pag1_img1.webp`, `pag2_img1.webp`, etc.)
- Tratamento de erros robusto
- Verifica existência do arquivo PDF antes de processar

## Requisitos

- Python 3.10+
- PyMuPDF (fitz)
- Pillow (PIL)

## Instalação

1. Clone o repositório:
```bash
git clone <seu-repositorio>
cd automation_pdf_images
```

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv .venv
```

3. Ative o ambiente virtual:
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

4. Instale as dependências:
```bash
pip install pymupdf pillow
```

## Uso

1. Coloque seu arquivo PDF na mesma pasta do script

2. Edite o arquivo `automation.py` e configure:
```python
nome_pdf = "seu_arquivo.pdf"  # Nome do seu PDF
pasta_saida = "imagens_output"  # Pasta onde as imagens serão salvas
```

3. Execute o script:
```bash
python automation.py
```

4. As imagens extraídas estarão na pasta configurada

## Exemplo de Saída

```
Abrindo seu_arquivo.pdf...
Processando página 1...
Processando página 2...
Processando página 3...
...
Sucesso! 45 imagens extraídas e salvas na pasta 'imagens_output'.
```

## Estrutura de Arquivos

```
automation_pdf_images/
├── automation.py          # Script principal
├── .gitignore            # Arquivos ignorados pelo Git
├── README.md             # Este arquivo
├── seu_arquivo.pdf       # Seu PDF (não versionado)
└── imagens_output/       # Pasta com imagens extraídas (não versionada)
    ├── pag1_img1.webp
    ├── pag2_img1.webp
    └── ...
```

## Configurações Avançadas

### Alterar qualidade do WebP

No arquivo `automation.py`, linha 47:
```python
image.save(caminho_completo, "WEBP", quality=85)  # Altere o valor (0-100)
```

- `quality=85`: Ótimo equilíbrio qualidade/tamanho (recomendado)
- `quality=100`: Máxima qualidade (arquivos maiores)
- `lossless=True`: Compressão sem perda (adicione como parâmetro)

## Problemas Comuns

### Erro: "O arquivo não foi encontrado"
- Verifique se o nome do PDF está correto
- Confirme que o PDF está na mesma pasta do script

### Erro ao processar imagem
- Algumas imagens do PDF podem estar corrompidas
- O script continua processando as demais imagens

## Licença

MIT

## Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.
