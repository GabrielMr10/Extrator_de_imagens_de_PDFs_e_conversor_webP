import fitz  # PyMuPDF
from PIL import Image
import io
import os

# Configurações
nome_pdf = "af_book_Harmos_DIGITAL.pdf"
pasta_saida = "imagens_harmos_webp"

# Verifica se o PDF existe
if not os.path.exists(nome_pdf):
    print(f"Erro: O arquivo '{nome_pdf}' não foi encontrado!")
    exit()

# Cria a pasta de saída se não existir
if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)

print(f"Abrindo {nome_pdf}...")
doc = fitz.open(nome_pdf)

contador = 0

for i in range(len(doc)):
    page = doc[i]
    image_list = page.get_images(full=True)
    
    # Se houver imagens na página
    if image_list:
        print(f"Processando página {i + 1}...")
        
        for image_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            
            try:
                # Carrega a imagem na memória com PIL
                image = Image.open(io.BytesIO(image_bytes))
                
                # Nome do arquivo: pagina_X_img_Y.webp
                nome_arquivo = f"pag{i+1}_img{image_index+1}.webp"
                caminho_completo = os.path.join(pasta_saida, nome_arquivo)
                
                # Converte e salva como WebP
                # quality=80 é um bom equilíbrio, lossles=True se quiser qualidade máxima
                image.save(caminho_completo, "WEBP", quality=85)
                contador += 1
                
            except Exception as e:
                print(f"Erro ao processar imagem na página {i+1}: {e}")

doc.close()
print(f"\nSucesso! {contador} imagens extraídas e salvas na pasta '{pasta_saida}'.")