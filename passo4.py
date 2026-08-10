import os
import cv2

# Configurações do Passo 4 - Alexandre Nassar de Peder
pasta_entrada = "divididas-com-bordas-do-meio"
pasta_saida = "divididas-sem-bordas-do-meio"

if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)
    print(f"Pasta '{pasta_saida}' criada.")

if not os.path.exists(pasta_entrada):
    print(f"Erro: Pasta {pasta_entrada} não encontrada.")
    exit()

print("Iniciando a remoção das bordinhas internas das colunas...")

arquivos = [f for f in os.listdir(pasta_entrada) if f.endswith(".png")]

for arquivo in arquivos:
    caminho_imagem = os.path.join(pasta_entrada, arquivo)
    imagem = cv2.imread(caminho_imagem)
    
    if imagem is None:
        continue
        
    altura, largura = imagem.shape[:2]
    
    # Define uma margem de corte fina para a borda do meio (ex: 15 pixels)
    margem_borda = 15 
    
    if arquivo.endswith("_esquerda.png"):
        # Coluna da esquerda: remove a bordinha do seu lado DIREITO
        imagem_limpa = imagem[0:altura, 0:(largura - margem_borda)]
        
    elif arquivo.endswith("_direita.png"):
        # Coluna da direita: remove a bordinha do seu lado ESQUERDO
        imagem_limpa = imagem[0:altura, margem_borda:largura]
    else:
        # Caso haja algum arquivo fora do padrão, mantém original
        imagem_limpa = imagem

    # Salva o resultado na nova pasta
    cv2.imwrite(os.path.join(pasta_saida, arquivo), imagem_limpa)
    print(f"Borda interna removida: {arquivo}")

print("\nPasso 4 concluído com sucesso!")
