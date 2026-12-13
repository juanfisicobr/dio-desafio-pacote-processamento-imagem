from pathlib import Path
from typing import Tuple, Union
from PIL import Image

ImagemEntrada = Union[Image.Image, str, Path]


def _garantir_imagem_pil(imagem: ImagemEntrada) -> Image.Image:
    """Garante que a entrada seja uma instância de PIL.Image.Image."""
    if isinstance(imagem, Image.Image):
        return imagem
    if isinstance(imagem, (str, Path)):
        return Image.open(imagem)
    raise TypeError(
        "A imagem deve ser um objeto PIL.Image.Image ou um caminho de arquivo (str/Path)."
    )


def converter_para_cinza(imagem: ImagemEntrada) -> Image.Image:
    """
    Reduz uma imagem colorida (3 canais RGB) para tons de cinza (1 canal, modo 'L'),
    aplicando manualmente a fórmula de luminosidade perceptiva:
        Cinza = 0.299 * R + 0.587 * G + 0.114 * B

    Nota de compatibilidade: imagens em formato PNG (RGBA) ou paleta (P) possuem
    4 canais ou índices inteiros, o que causaria erro ao desempacotar (r, g, b).
    Por isso, normalizamos previamente para 'RGB'.
    """
    img = _garantir_imagem_pil(imagem)
    if img.mode == "L":
        return img.copy()

    img_rgb = img.convert("RGB")
    largura, altura = img_rgb.size
    pixels_rgb = img_rgb.load()

    imagem_cinza = Image.new("L", (largura, altura))
    pixels_cinza = imagem_cinza.load()

    for y in range(altura):
        for x in range(largura):
            r, g, b = pixels_rgb[x, y]
            valor_cinza = int(0.299 * r + 0.587 * g + 0.114 * b)
            pixels_cinza[x, y] = valor_cinza

    return imagem_cinza


def binarizar_imagem(imagem: ImagemEntrada, limiar: int = 127) -> Image.Image:
    """
    Converte uma imagem para representação estritamente binária (preto e branco,
    modo '1' de 1 bit por pixel) utilizando um limiar (threshold) entre 0 e 255.

    Se a imagem fornecida ainda estiver colorida, ela é automaticamente convertida
    para tons de cinza antes da binarização.
    """
    if not (0 <= limiar <= 255):
        raise ValueError("O limiar (threshold) deve estar entre 0 e 255.")

    img = _garantir_imagem_pil(imagem)
    imagem_cinza = img if img.mode == "L" else converter_para_cinza(img)

    largura, altura = imagem_cinza.size
    pixels_cinza = imagem_cinza.load()

    imagem_binaria = Image.new("1", (largura, altura))
    pixels_binarios = imagem_binaria.load()

    for y in range(altura):
        for x in range(largura):
             pixels_binarios[x, y] = 1 if pixels_cinza[x, y] > limiar else 0

    return imagem_binaria


def reduzir_dimensionalidade(
    imagem: ImagemEntrada, limiar: int = 127
) -> Tuple[Image.Image, Image.Image]:
    """
    Executa o fluxo completo de redução de dimensionalidade:
    1. Conversão RGB -> Escala de Cinza (modo 'L')
    2. Binarização Escala de Cinza -> Preto e Branco (modo '1')

    Retorna uma tupla: (imagem_cinza, imagem_binaria).
    """
    imagem_cinza = converter_para_cinza(imagem)
    imagem_binaria = binarizar_imagem(imagem_cinza, limiar=limiar)
    return imagem_cinza, imagem_binaria
