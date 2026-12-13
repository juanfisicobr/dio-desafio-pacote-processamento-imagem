# processamento_imagem (`processamento-imagem-juanfisicobr`)

Pacote Python desenvolvido para o Desafio de Projeto da **DIO (Digital Innovation One)** sobre criação e publicação de pacotes de processamento de imagens em Python.

Este projeto integra:
- **Opção B (Principal — Redução de Dimensionalidade com Pillow):** conversão manual ponderada de imagens coloridas (RGB/RGBA) para **tons de cinza** e **binarização** (preto e branco) por limiar (*threshold*), reduzindo a complexidade matricial para tarefas de Visão Computacional e Machine Learning sem depender de bibliotecas pesadas.
- **Opção A (Modernizada — Processamento com `scikit-image` e `matplotlib`):** comparação estrutural (SSIM), transferência de histograma, redimensionamento proporcional e plotagem comparativa, com correção completa de bugs legados e incompatibilidades de versões recentes.

---

## Estrutura do Pacote

```text
dio-desafio-pacote-processamento-imagem/
├── processamento_imagem/
│   ├── __init__.py
│   ├── processamento/
│   │   ├── __init__.py
│   │   ├── reducao.py       # Conversão para tons de cinza e binarização (Pillow)
│   │   ├── combinar.py      # Similaridade estrutural (SSIM) e transferência de histograma
│   │   └── transformar.py   # Redimensionamento proporcional (Pillow / scikit-image)
│   └── utilidades/
│       ├── __init__.py
│       ├── io.py            # Leitura e escrita de imagens (Pillow / scikit-image)
│       └── plot.py          # Visualização de resultados e histogramas (Matplotlib)
├── tests/
│   └── test_pacote.py       # Testes automatizados do pacote
├── LICENSE
├── README.md
├── requirements.txt
└── setup.py
```

---

## Instalação

Instalação via **TestPyPI**:

```bash
pip install -i https://test.pypi.org/simple/ processamento-imagem-juanfisicobr
```

> **Dica:** caso esteja em um ambiente virtual limpo (onde `Pillow` e `numpy` ainda não estejam instalados), adicione `--extra-index-url https://pypi.org/simple/` para resolver as dependências a partir do PyPI oficial:
> ```bash
> pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ processamento-imagem-juanfisicobr
> ```

Instalação via **PyPI** (leve, inclui **Pillow** e **NumPy** para redução de dimensionalidade, redimensionamento e I/O):

```bash
pip install processamento-imagem-juanfisicobr
```

Para instalar também os recursos opcionais de `scikit-image` e visualização com `matplotlib`:

```bash
pip install "processamento-imagem-juanfisicobr[avancado]"
```

Instalação local em modo de desenvolvimento a partir deste repositório:

```bash
pip install -e .
```

---

## Como Usar

### 1. Redução de Dimensionalidade (Opção B — Tons de Cinza e Binarização)

A redução converte uma matriz tridimensional $(H \times W \times 3)$ em um único canal de luminosidade usando a ponderação perceptiva:

$$\text{Cinza} = 0{,}299 \cdot R + 0{,}587 \cdot G + 0{,}114 \cdot B$$

Em seguida, aplica um limiar (*threshold*, padrão `127`) para gerar uma imagem binária de 1 bit (`0` = preto, `1` = branco):

```python
from processamento_imagem import (
    reduzir_dimensionalidade,
    converter_para_cinza,
    binarizar_imagem,
    salvar_imagem_pil,
)

# Fluxo completo em uma única chamada
img_cinza, img_binaria = reduzir_dimensionalidade("entrada.jpg", limiar=127)

salvar_imagem_pil(img_cinza, "saida_cinza.png")
salvar_imagem_pil(img_binaria, "saida_binaria.png")

# Ou passo a passo
cinza = converter_para_cinza("entrada.jpg")
binaria = binarizar_imagem(cinza, limiar=140)
```

### 2. Redimensionamento e Comparação (Opção A Modernizada)

```python
from processamento_imagem import (
    ler_imagem_pil,
    redimensionar_imagem,
    ler_imagem,
    encontrar_diferenca,
    transferir_histograma,
)

# Redimensionando um objeto PIL.Image para 50% do tamanho original
img = ler_imagem_pil("entrada.jpg")
img_menor = redimensionar_imagem(img, proporcao=0.5)

# Comparação SSIM e transferência de histograma (requer extra [avancado])
arr1 = ler_imagem("foto1.jpg")
arr2 = ler_imagem("foto2.jpg")
mapa_diferenca = encontrar_diferenca(arr1, arr2)
arr_ajustada = transferir_histograma(arr1, arr2)
```

---

## Relatório Técnico: Tratamento de Código Legado e Incompatibilidades de Versão

Durante a adaptação do repositório de referência e implementação da solução alternativa em **Python 3.12+** com versões modernas das bibliotecas (**Pillow 10–13**, **NumPy 2.x**, **setuptools 78+**, **scikit-image >= 0.20**), foram identificados, documentados e corrigidos os seguintes problemas de código legado:

| # | Componente | Problema Identificado no Código Legado | Causa / Versão Afetada | Solução Aplicada |
|---|------------|----------------------------------------|------------------------|------------------|
| 1 | Estrutura de pastas | Diretório do pacote nomeado com hifens (`dio-desafio-pacote-processamento-imagem`) | O Python não permite hifens em identificadores de `import` (`SyntaxError`, violação da PEP 8) | Diretório renomeado para `processamento_imagem`, mantendo o nome de distribuição separado no `setup.py`. |
| 2 | `setup.py` + `requirements.txt` | Linhas comentadas (`#bleach==3.1.5`) eram lidas por `splitlines()` e repassadas a `install_requires` | `setuptools >= 67` / `packaging >= 22` rejeita comentários com `InvalidRequirement` | Filtragem explícita no `setup.py` ignorando linhas vazias e iniciadas por `#`, além de limpeza do `requirements.txt`. |
| 3 | `setup.py` (Windows) | `open("README.md", "r")` sem codificação explícita | No Windows, o encoding padrão `cp1252` falha (`UnicodeDecodeError`) ao ler caracteres acentuados em UTF-8 | Adicionado `encoding="utf-8"` na leitura de `README.md` e `requirements.txt`. |
| 4 | `reducao.py` (Pillow) | Desempacotamento direto `r, g, b = imagem.getpixel((x, y))` do artigo original | Imagens PNG (`RGBA`, 4 canais) ou indexadas (`P`, 1 inteiro) lançam `ValueError: too many values to unpack` ou `TypeError` | Normalização prévia com `img.convert("RGB")` e acesso otimizado via `img.load()`. |
| 5 | `transformar.py` (Pillow) | Uso legado de `Image.ANTIALIAS` em tutoriais antigos | Removido no `Pillow >= 10.0.0` (`AttributeError`) | Uso compatível de `getattr(Image, "Resampling", Image).LANCZOS`. |
| 6 | `combinar.py` (`scikit-image`) | `match_histograms(..., multichannel=True)` | Parâmetro `multichannel` depreciado na `0.19` e **removido** no `scikit-image >= 0.20` (`TypeError`) | Inspeção dinâmica da assinatura para usar `channel_axis=-1` nas versões modernas com fallback legado. |
| 7 | `combinar.py` (`scikit-image`) | `structural_similarity(gray1, gray2, full=True)` em arrays `float64` | `scikit-image >= 0.20` exige `data_range` explícito para imagens em ponto flutuante (`ValueError`) | Cálculo e passagem automática de `data_range` quando suportado pela assinatura. |
| 8 | `combinar.py` / `transformar.py` | Bugs no código de referência: `image1.shappe`, `dif_image.np.min(...)`, variável indefinida `imagem` vs `image`, e divisão por zero em imagens idênticas | Erros de digitação e casos de borda no projeto legado | Correção de todos os atributos/variáveis e guarda contra divisão por zero quando `max == min`. |

---

## Executando os Testes Localmente

```bash
python -m unittest discover -s tests -v
```

---

## Autor

**juanfisicobr** — [GitHub](https://github.com/juanfisicobr/dio-desafio-pacote-processamento-imagem)

## Licença

Distribuído sob a licença [MIT](LICENSE).
