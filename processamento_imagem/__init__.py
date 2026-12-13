"""
Pacote de processamento e redução de dimensionalidade em imagens (Desafio DIO).
"""

from .processamento import (
    binarizar_imagem,
    converter_para_cinza,
    encontrar_diferenca,
    redimensionar_imagem,
    reduzir_dimensionalidade,
    transferir_histograma,
)
from .utilidades import (
    ler_imagem,
    ler_imagem_pil,
    plot_histogram,
    plot_image,
    plot_reducao_dimensionalidade,
    plot_result,
    salvar_imagem,
    salvar_imagem_pil,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "converter_para_cinza",
    "binarizar_imagem",
    "reduzir_dimensionalidade",
    "encontrar_diferenca",
    "transferir_histograma",
    "redimensionar_imagem",
    "ler_imagem_pil",
    "salvar_imagem_pil",
    "ler_imagem",
    "salvar_imagem",
    "plot_image",
    "plot_result",
    "plot_reducao_dimensionalidade",
    "plot_histogram",
]
