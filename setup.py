from setuptools import find_packages, setup

with open("README.md", "r", encoding="utf-8") as f:
    page_description = f.read()

with open("requirements.txt", "r", encoding="utf-8") as f:
    requirements = [
        line.strip()
        for line in f
        if line.strip() and not line.strip().startswith("#")
    ]

setup(
    name="processamento-imagem-juanfisicobr",
    version="0.1.0",
    author="juanfisicobr",
    description="Pacote de redução de dimensionalidade e processamento de imagens em Python (Desafio DIO)",
    long_description=page_description,
    long_description_content_type="text/markdown",
    url="https://github.com/juanfisicobr/dio-desafio-pacote-processamento-imagem",
    packages=find_packages(exclude=["tests", "tests.*"]),
    install_requires=requirements,
    extras_require={
        "avancado": [
            "scikit-image>=0.19.0",
            "matplotlib>=3.5.0",
        ],
    },
    license="MIT",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
        "Topic :: Multimedia :: Graphics",
    ],
    python_requires=">=3.8",
)
