import numpy as np
import matplotlib.pyplot as plt

# Tamanho padrão de um chunk (Minecraft)
CHUNK_SIZE = 16
VOXELS_TOTAIS = CHUNK_SIZE ** 3


def gerar_chunk(porcentagem_ar=0.9):
    # 0 = ar, valores > 0 = blocos sólidos
    chunk = np.zeros((CHUNK_SIZE, CHUNK_SIZE, CHUNK_SIZE), dtype=np.int8)

    qtd_blocos = int(VOXELS_TOTAIS * (1 - porcentagem_ar))

    # Escolhe posições aleatórias para blocos sólidos
    indices = np.random.choice(VOXELS_TOTAIS, qtd_blocos, replace=False)
    x, y, z = np.unravel_index(indices, chunk.shape)

    # Tipos de bloco fictícios (1 a 3)
    chunk[x, y, z] = np.random.randint(1, 4, size=qtd_blocos)

    return chunk


# -----------------------------
# Métodos de armazenamento
# -----------------------------

def tamanho_bruto(chunk):
    return chunk.nbytes


def tamanho_esparso(chunk):
    ativos = np.count_nonzero(chunk)
    # 3 bytes para coordenadas + 1 byte para tipo
    return ativos * 4


def tamanho_rle(chunk):
    dados = chunk.flatten()
    if len(dados) == 0:
        return 0

    tamanho = 0
    atual = dados[0]
    cont = 0

    for v in dados:
        if v == atual and cont < 255:
            cont += 1
        else:
            tamanho += 2  # (valor, contagem)
            atual = v
            cont = 1

    tamanho += 2
    return tamanho


# -----------------------------
# Teste
# -----------------------------

vazio = 0.90
chunk = gerar_chunk(vazio)

bruto = tamanho_bruto(chunk)
esparso = tamanho_esparso(chunk)
rle = tamanho_rle(chunk)

print(f"Chunk com {int(vazio * 100)}% de ar")
print(f"Bruto:   {bruto} bytes")
print(f"Esparso: {esparso} bytes ({esparso / bruto * 100:.1f}%)")
print(f"RLE:     {rle} bytes ({rle / bruto * 100:.1f}%)")


# -----------------------------
# Gráfico
# -----------------------------

metodos = ['Array 3D', 'Esparsa', 'RLE']
valores = [bruto, esparso, rle]
cores = ['#ff9999', '#66b3ff', '#99ff99']

plt.figure(figsize=(8, 5))
barras = plt.bar(metodos, valores, color=cores)

plt.ylabel('Memória (bytes)')
plt.title(f'Comparação de armazenamento ({int(vazio * 100)}% vazio)')
plt.bar_label(barras, fmt='%d')

plt.tight_layout()
plt.savefig('grafico_compressao.png')
plt.show()
