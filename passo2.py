import os
import cv2

# Configurações iniciais baseado nas instruções do Alexandre Nassar de Peder
pasta_entrada = "imagens-convertidas"
pasta_saida = "sem-bordas-externas"

if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)
    print(f"Pasta '{pasta_saida}' criada com sucesso.")

if not os.path.exists(pasta_entrada):
    print(f"Erro: A pasta '{pasta_entrada}' não foi encontrada! Execute o passo 1 primeiro.")
    exit()

print("Iniciando a remoção das bordas externas de cada página...")

# Lista todos os arquivos PNG da pasta de entrada
arquivos = [f for f in os.listdir(pasta_entrada) if f.endswith(".png")]

for arquivo in arquivos:
    caminho_imagem = os.path.join(pasta_entrada, arquivo)
    imagem = cv2.imread(caminho_imagem)
    
    if imagem is None:
        continue
        
    # Obtém as dimensões originais da imagem (Altura, Largura)
    altura, largura = imagem.shape[:2]
    
    # Define as coordenadas do corte (removendo bordas externas/margens fixas)
    # Ajuste os valores percentuais se precisar cortar mais ou menos das bordas
    y_inicial = int(altura * 0.04)  # Remove 4% do topo
    y_final = int(altura * 0.96)    # Remove 4% do rodapé
    x_inicial = int(largura * 0.05) # Remove 5% da margem esquerda
    x_final = int(largura * 0.95)   # Remove 5% da margem direita
    
    # Realiza o corte via fatiamento de matriz (crop)
    imagem_cortada = imagem[y_inicial:y_final, x_inicial:x_final]
    
    # Salva o resultado na pasta de saída com o mesmo nome
    caminho_salvar = os.path.join(pasta_saida, arquivo)
    cv2.imwrite(caminho_salvar, imagem_cortada)
    print(f"Bordas removidas: {arquivo} -> Salvo em {pasta_saida}")

print("\nPasso 2 concluído com sucesso!")
