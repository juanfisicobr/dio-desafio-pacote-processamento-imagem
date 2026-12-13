from typing import Union
import numpy as np
from PIL import Image


def redimensionar_imagem(
    image: Union[np.ndarray, Image.Image], proporcao: float
) -> Union[np.ndarray, Image.Image]:
    """
    Redimensiona uma imagem (objeto PIL.Image ou array NumPy) mantendo a proporção.

    Correções aplicadas sobre o código legado:
    - Corrigido `NameError` onde o parâmetro era `image`, mas chamava-se `resize(imagem, ...)`.
    - No Pillow >= 10.0.0, `Image.ANTIALIAS` foi removido em favor de `Image.Resampling.LANCZOS`.
    """
    assert 0 < proporcao <= 1, "Informe uma proporção maior que 0 e menor ou igual a 1!"

    if isinstance(image, Image.Image):
        nova_largura = max(1, round(image.width * proporcao))
        nova_altura = max(1, round(image.height * proporcao))
        filtro = getattr(Image, "Resampling", Image).LANCZOS
        return image.resize((nova_largura, nova_altura), resample=filtro)

    from skimage.transform import resize

    height = max(1, round(image.shape[0] * proporcao))
    width = max(1, round(image.shape[1] * proporcao))
    imagem_redimensionada = resize(image, (height, width), anti_aliasing=True)
    return imagem_redimensionada
