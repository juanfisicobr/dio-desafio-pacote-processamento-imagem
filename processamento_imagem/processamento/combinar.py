import inspect
import numpy as np


def _para_cinza_skimage(image: np.ndarray) -> np.ndarray:
    """Converte array RGB/RGBA para escala de cinza de forma compatível com scikit-image >= 0.19."""
    from skimage.color import rgb2gray

    if image.ndim == 2:
        return image.astype(np.float64)
    if image.ndim == 3 and image.shape[2] == 4:
        # Remove canal alfa (RGBA -> RGB) para evitar ValueError no rgb2gray moderno
        image = image[:, :, :3]
    return rgb2gray(image)


def encontrar_diferenca(image1: np.ndarray, image2: np.ndarray) -> np.ndarray:
    """
    Calcula a similaridade estrutural (SSIM) entre duas imagens de mesmo formato
    e retorna o mapa de diferenças normalizado no intervalo [0, 1].

    Correções aplicadas sobre o código legado:
    - Corrigido typo `image1.shappe` -> `image1.shape`.
    - Corrigido typo `dif_image.np.min(dif_image)` -> `dif_image - np.min(dif_image)`.
    - Adicionado `data_range=1.0` exigido pelo `scikit-image >= 0.20` para arrays float.
    - Tratamento de divisão por zero quando as duas imagens são idênticas.
    """
    from skimage.metrics import structural_similarity

    assert image1.shape == image2.shape, "Informe 2 imagens com mesmo formato!"
    gray_image1 = _para_cinza_skimage(image1)
    gray_image2 = _para_cinza_skimage(image2)

    sig = inspect.signature(structural_similarity)
    kwargs = {"full": True}
    if "data_range" in sig.parameters:
        amplitude = float(max(gray_image1.max(), gray_image2.max()) - min(gray_image1.min(), gray_image2.min()))
        kwargs["data_range"] = amplitude if amplitude > 0 else 1.0

    score, dif_image = structural_similarity(gray_image1, gray_image2, **kwargs)
    print(f"Similaridade das imagens: {score:.4f}")

    denominador = np.max(dif_image) - np.min(dif_image)
    if denominador == 0:
        return np.zeros_like(dif_image)

    dif_image_normalizado = (dif_image - np.min(dif_image)) / denominador
    return dif_image_normalizado


def transferir_histograma(image1: np.ndarray, image2: np.ndarray) -> np.ndarray:
    """
    Transfere a distribuição de histograma da `image2` para a `image1`.

    Correção de compatibilidade:
    - O parâmetro `multichannel=True` foi depreciado no `scikit-image 0.19` e removido
      no `scikit-image 0.20`, sendo substituído por `channel_axis=-1`.
    """
    from skimage.exposure import match_histograms

    sig = inspect.signature(match_histograms)
    if "channel_axis" in sig.parameters:
        eixo_canal = -1 if image1.ndim == 3 else None
        return match_histograms(image1, image2, channel_axis=eixo_canal)

    return match_histograms(image1, image2, multichannel=(image1.ndim == 3))
