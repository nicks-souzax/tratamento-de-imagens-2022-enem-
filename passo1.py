import os
from pdf2image import convert_from_path

# Configurações iniciais baseado nas instruções do Alexandre Nassar de Peder
nome_pdf = "enem_2022_d1_amarelo.pdf"  # Certifique-se de que o nome do PDF está exatamente igual
pasta_saida = "imagens-convertidas"

# Criar a pasta de saída se ela não existir
if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)
    print(f"Pasta '{pasta_saida}' criada com sucesso.")

print("Iniciando a conversão do PDF para imagens PNG... Isso pode levar alguns segundos.")

try:
    # Converte o PDF completo (300 DPI garante qualidade perfeita para o corte posterior)
    paginas = convert_from_path(nome_pdf, dpi=300)
    
    # Salva página por página com nomes limpos e sequenciais
    for i, pagina in enumerate(paginas):
        numero_pagina = i + 1
        nome_arquivo = f"pagina_{numero_pagina:02d}.png"
        caminho_completo = os.path.join(pasta_saida, nome_arquivo)
        
        pagina.save(caminho_completo, "PNG")
        print(f"Salvo: {nome_arquivo}")
        
    print("\nConversão concluída com sucesso!")
    print("AVISO: Agora siga a OBS5. Vá na pasta 'imagens-convertidas' e delete manualmente:")
    print("-> pagina_01.png (Capa)")
    print("-> pagina_19.png (Proposta de Redação)")
    print("-> pagina_32.png (Rascunho)")

except Exception as e:
    print(f"\nErro ao converter o PDF: {e}")
    print("Verifique se o nome do PDF está correto e se o Poppler está instalado/configurado no PATH.")
