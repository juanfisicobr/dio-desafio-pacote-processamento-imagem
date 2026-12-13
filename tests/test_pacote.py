import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image

from processamento_imagem import (
    __version__,
    binarizar_imagem,
    converter_para_cinza,
    encontrar_diferenca,
    ler_imagem,
    ler_imagem_pil,
    redimensionar_imagem,
    reduzir_dimensionalidade,
    salvar_imagem,
    salvar_imagem_pil,
    transferir_histograma,
)


class TestReducaoDimensionalidade(unittest.TestCase):
    def test_versao_definida(self):
        self.assertEqual(__version__, "0.1.0")

    def test_converter_para_cinza_formula_rgb(self):
        img = Image.new("RGB", (2, 1))
        img.putpixel((0, 0), (100, 150, 200))
        img.putpixel((1, 0), (255, 0, 0))

        cinza = converter_para_cinza(img)
        self.assertEqual(cinza.mode, "L")
        self.assertEqual(cinza.size, (2, 1))

        esperado_0 = int(0.299 * 100 + 0.587 * 150 + 0.114 * 200)
        esperado_1 = int(0.299 * 255 + 0.587 * 0 + 0.114 * 0)
        self.assertEqual(cinza.getpixel((0, 0)), esperado_0)
        self.assertEqual(cinza.getpixel((1, 0)), esperado_1)

    def test_converter_para_cinza_suporta_rgba(self):
        img_rgba = Image.new("RGBA", (4, 4), (50, 100, 150, 128))
        cinza = converter_para_cinza(img_rgba)
        self.assertEqual(cinza.mode, "L")
        self.assertEqual(cinza.size, (4, 4))

    def test_binarizar_imagem_limiar(self):
        cinza = Image.new("L", (3, 1))
        cinza.putpixel((0, 0), 50)
        cinza.putpixel((1, 0), 127)
        cinza.putpixel((2, 0), 128)

        binaria = binarizar_imagem(cinza, limiar=127)
        self.assertEqual(binaria.mode, "1")
        self.assertEqual(binaria.getpixel((0, 0)), 0)
        self.assertEqual(binaria.getpixel((1, 0)), 0)
        self.assertNotEqual(binaria.getpixel((2, 0)), 0)

    def test_binarizar_limiar_invalido(self):
        img = Image.new("L", (2, 2), 100)
        with self.assertRaises(ValueError):
            binarizar_imagem(img, limiar=300)

    def test_fluxo_completo_io_e_redimensionamento(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            caminho_entrada = Path(tmpdir) / "entrada.png"
            caminho_cinza = Path(tmpdir) / "cinza.png"
            caminho_binaria = Path(tmpdir) / "binaria.png"
            caminho_array = Path(tmpdir) / "array.png"

            original = Image.new("RGB", (20, 10), (200, 100, 50))
            salvar_imagem_pil(original, caminho_entrada)

            cinza, binaria = reduzir_dimensionalidade(caminho_entrada, limiar=100)
            salvar_imagem_pil(cinza, caminho_cinza)
            salvar_imagem_pil(binaria, caminho_binaria)

            self.assertTrue(caminho_cinza.exists())
            self.assertTrue(caminho_binaria.exists())

            recarregada = ler_imagem_pil(caminho_cinza)
            reduzida = redimensionar_imagem(recarregada, 0.5)
            self.assertEqual(reduzida.size, (10, 5))

            arr = ler_imagem(caminho_entrada)
            self.assertEqual(arr.shape, (10, 20, 3))
            salvar_imagem(arr, caminho_array)
            self.assertTrue(caminho_array.exists())


class TestCompatibilidadeSkimageModerno(unittest.TestCase):
    def test_combinar_com_assinatura_moderna_skimage(self):
        """Valida suporte a channel_axis e data_range do scikit-image >= 0.20."""
        fake_skimage = types.ModuleType("skimage")
        fake_color = types.ModuleType("skimage.color")
        fake_exposure = types.ModuleType("skimage.exposure")
        fake_metrics = types.ModuleType("skimage.metrics")

        fake_color.rgb2gray = lambda img: img.mean(axis=2).astype(np.float64) / 255.0

        def fake_match_histograms(image, reference, *, channel_axis=None):
            return image.copy()

        def fake_structural_similarity(im1, im2, *, full=False, data_range=None):
            if data_range is None:
                raise ValueError("data_range obrigatório no scikit-image >= 0.20")
            diff = np.abs(im1 - im2)
            return (0.95, diff) if full else 0.95

        fake_exposure.match_histograms = fake_match_histograms
        fake_metrics.structural_similarity = fake_structural_similarity

        modulos = {
            "skimage": fake_skimage,
            "skimage.color": fake_color,
            "skimage.exposure": fake_exposure,
            "skimage.metrics": fake_metrics,
        }
        img1 = np.zeros((4, 4, 3), dtype=np.uint8)
        img2 = np.full((4, 4, 3), 128, dtype=np.uint8)
        img2[0, 0] = 255

        with patch.dict(sys.modules, modulos):
            diff_norm = encontrar_diferenca(img1, img2)
            self.assertEqual(diff_norm.shape, (4, 4))
            self.assertAlmostEqual(float(diff_norm.min()), 0.0)
            self.assertAlmostEqual(float(diff_norm.max()), 1.0)

            ajustada = transferir_histograma(img1, img2)
            self.assertEqual(ajustada.shape, img1.shape)


if __name__ == "__main__":
    unittest.main()
