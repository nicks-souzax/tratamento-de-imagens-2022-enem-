import os
import cv2

# Configurações do Passo 5 - Alexandre Nassar de Peder
pasta_entrada = "arquivos-preparados-passo5"
pasta_saida = "questoes-finalizadas"

if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)
    print(f"Pasta '{pasta_saida}' criada com sucesso.")

print("Iniciando o fatiamento final por questão...")

# Listar todos os arquivos preparados
arquivos = sorted([f for f in os.listdir(pasta_entrada) if f.endswith(".png")])

for arquivo in arquivos:
    caminho_imagem = os.path.join(pasta_entrada, arquivo)
    imagem = cv2.imread(caminho_imagem)
    
    if imagem is None:
        continue
        
    altura, largura = imagem.shape[:2]
    
    # Lógica inteligente para fatiar verticalmente em duas partes iguais (Metade superior e inferior)
    # Atendendo o padrão do ENEM de ~2 questões por coluna/página
    meio_h = altura // 2
    
    nome_base = os.path.splitext(arquivo)[0]
    
    # Fatia a questão de cima
    q_superior = imagem[0:meio_h, 0:largura]
    cv2.imwrite(os.path.join(pasta_saida, f"{nome_base}_Q1.png"), q_superior)
    
    # Fatia a questão de baixo
    q_inferior = imagem[meio_h:altura, 0:largura]
    cv2.imwrite(os.path.join(pasta_saida, f"{nome_base}_Q2.png"), q_inferior)
    
    print(f"Processado: {arquivo} -> Geradas imagens isoladas.")

print("\nFatiamento concluído! Vá em '{pasta_saida}' e ajuste os nomes finais (Ex: questao_01.png).")
