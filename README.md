# Estudos de Visão Computacional

Repositório pessoal com meus códigos de estudo em Visão Computacional com Python e OpenCV.

## Arquivos
- `src/imagem_1.py` — redimensionamento, escala de cinza e detecção facial com Haar Cascade.

## Instalação
```bash
pip install -r requirements.txt
```

## Como executar `src/imagem_1.py`
O detector Haar Cascade é carregado diretamente do `opencv-python` (`cv2.data.haarcascades`), então não é necessário baixar o arquivo `.xml`.

Para testar com suas próprias fotos:
1. Crie uma pasta `images/` na raiz do repositório.
2. Adicione duas imagens contendo rostos com os nomes:
   - `images/people1.jpg`
   - `images/people2.jpg`
3. Execute (a partir da raiz do repositório):
```bash
python src/imagem_1.py
```
