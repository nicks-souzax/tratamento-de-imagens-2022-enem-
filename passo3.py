import os
import cv2

# Configurações do Passo 3 - Alexandre Nassar de Peder
pasta_entrada = "sem-bordas-externas"
pasta_saida = "divididas-com-bordas-do-meio"

if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)
    print(f"Pasta '{pasta_saida}' criada.")

if not os.path.exists(pasta_entrada):
    print(f"Erro: Pasta {pasta_entrada} não encontrada.")
    exit()

print("Iniciando a divisão das colunas ao meio...")

# Lista apenas os arquivos PNG que sobraram na raiz da pasta sem-bordas-externas
arquivos = [f for f in os.listdir(pasta_entrada) if f.endswith(".png")]

for arquivo in arquivos:
    caminho_imagem = os.path.join(pasta_entrada, arquivo)
    imagem = cv2.imread(caminho_imagem)
    
    if imagem is None:
        continue
        
    altura, largura = imagem.shape[:2]
    meio = largura // 2
    
    # Nome base do arquivo para diferenciar lado esquerdo e direito
    nome_base = os.path.splitext(arquivo)[0]
    
    # Corte da Coluna Esquerda
    coluna_esquerda = imagem[0:altura, 0:meio]
    cv2.imwrite(os.path.join(pasta_saida, f"{nome_base}_esquerda.png"), coluna_esquerda)
    
    # Corte da Coluna Direita
    coluna_direita = imagem[0:altura, meio:largura]
    cv2.imwrite(os.path.join(pasta_saida, f"{nome_base}_direita.png"), coluna_direita)
    
    print(f"Dividido: {arquivo} -> Esquerda e Direita geradas.")

print("\nPasso 3 concluído com sucesso!")
