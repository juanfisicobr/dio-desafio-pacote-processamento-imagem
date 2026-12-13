def plot_image(image, titulo: str = ""):
    """Exibe uma única imagem utilizando Matplotlib."""
    import matplotlib.pyplot as plt

    plt.figure(figsize=(12, 4))
    if titulo:
        plt.title(titulo)
    plt.imshow(image, cmap="gray")
    plt.axis("off")
    plt.show()


def plot_result(*args):
    """
    Exibe múltiplas imagens lado a lado para comparação.
    Corrigido bug legado quando apenas 1 imagem era passada (`axis` não era iterável).
    """
    import matplotlib.pyplot as plt

    numero_imagens = len(args)
    if numero_imagens == 0:
        raise ValueError("Informe ao menos uma imagem para exibição.")

    fig, axis = plt.subplots(nrows=1, ncols=numero_imagens, figsize=(12, 4))
    if numero_imagens == 1:
        axis = [axis]

    names = [f"Image {i}" for i in range(1, numero_imagens)]
    names.append("Result")
    for ax, name, image in zip(axis, names, args):
        ax.set_title(name)
        ax.imshow(image, cmap="gray")
        ax.axis("off")
    fig.tight_layout()
    plt.show()


def plot_reducao_dimensionalidade(imagem_original, imagem_cinza, imagem_binaria):
    """
    Exibe lado a lado as 3 etapas da redução de dimensionalidade (Opção B):
    Original (RGB) -> Tons de Cinza ('L') -> Binarizada ('1').
    """
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(14, 4))
    etapas = [
        ("Original (RGB)", imagem_original, None),
        ("Tons de Cinza", imagem_cinza, "gray"),
        ("Binarizada (Preto e Branco)", imagem_binaria, "gray"),
    ]
    for ax, (titulo, img, cmap) in zip(axes, etapas):
        ax.set_title(titulo)
        ax.imshow(img, cmap=cmap)
        ax.axis("off")
    fig.tight_layout()
    plt.show()


def plot_histogram(image):
    """Exibe os histogramas dos canais R, G e B de uma imagem colorida."""
    import matplotlib.pyplot as plt
    import numpy as np

    arr = np.asarray(image)
    if arr.ndim < 3 or arr.shape[2] < 3:
        raise ValueError("plot_histogram requer uma imagem colorida com ao menos 3 canais (RGB).")

    fig, axis = plt.subplots(
        nrows=1, ncols=3, figsize=(12, 4), sharex=True, sharey=True
    )
    colors = ["red", "green", "blue"]
    for index, (ax, color) in enumerate(zip(axis, colors)):
        ax.set_title(f"{color.title()} histograma")
        ax.hist(arr[:, :, index].ravel(), bins=256, color=color, alpha=0.8)
    fig.tight_layout()
    plt.show()
