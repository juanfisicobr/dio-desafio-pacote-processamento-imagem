from pathlib import Path
from typing import Union
import numpy as np
from PIL import Image

Caminho = Union[str, Path]


def ler_imagem_pil(path: Caminho) -> Image.Image:
    """Carrega uma imagem utilizando Pillow (PIL.Image)."""
    return Image.open(path)


def salvar_imagem_pil(image: Image.Image, path: Caminho) -> None:
    """Salva um objeto PIL.Image no caminho especificado."""
    destino = Path(path)
    destino.parent.mkdir(parents=True, exist_ok=True)
    image.save(destino)


def ler_imagem(path: Caminho, is_gray: bool = False) -> np.ndarray:
    """
    Carrega uma imagem como array NumPy.
    Utiliza `scikit-image` se disponível; caso contrário, utiliza Pillow como fallback.
    """
    try:
        from skimage.io import imread

        return imread(path, as_gray=is_gray)
    except ImportError:
        img = Image.open(path)
        if is_gray:
            img = img.convert("L")
        return np.asarray(img)


def salvar_imagem(image: Union[np.ndarray, Image.Image], path: Caminho) -> None:
    """
    Salva uma imagem (PIL.Image ou array NumPy) em disco.
    """
    destino = Path(path)
    destino.parent.mkdir(parents=True, exist_ok=True)

    if isinstance(image, Image.Image):
        image.save(destino)
        return

    try:
        from skimage.io import imsave

        imsave(str(destino), image)
    except ImportError:
        arr = image
        if np.issubdtype(arr.dtype, np.floating) and arr.max() <= 1.0:
            arr = (arr * 255).clip(0, 255).astype(np.uint8)
        Image.fromarray(arr).save(destino)


# Alias mantido para retrocompatibilidade com o repositório original
salvar_image = salvar_imagem
