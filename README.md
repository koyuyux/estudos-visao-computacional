# Estudos de Visão Computacional

Repositório pessoal com meus códigos de estudo em Visão Computacional com Python e OpenCV.

## Arquivos
- `src/imagem_1.py` — redimensionamento, escala de cinza e detecção facial com Haar Cascade.
- `src/detector_carros.py` — conversão para escala de cinza e detecção de carros com Haar Cascade (`cascades/cars.xml`).
- `src/detector_relogio.py` — conversão para escala de cinza e detecção de relógios com Haar Cascade (`cascades/clocks.xml`).
- `src/Detector_Face_Dlib.py` — conversão para escala de cinza e detecção facial com Dlib (detector HOG `get_frontal_face_detector`).
- `src/Detector_Face_CNN.py` — conversão para escala de cinza e detecção facial com Dlib usando modelo CNN (`Weights/mmod_human_face_detector.dat`), exibindo a confiança de cada detecção.
- `src/Camera_Face.py` — detecção facial em tempo real pela webcam usando Haar Cascade (`cascades/haarcascade_frontalface_default.xml`).

## Instalação
```bash
pip install -r requirements.txt
```

> **Nota:** O pacote `dlib-bin` é usado no lugar de `dlib` para instalar a versão pré-compilada (sem precisar de CMake ou Visual Studio Build Tools no Windows) e continua sendo importado como `import dlib`.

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

## Como executar `src/detector_carros.py`
1. Coloque uma imagem com carros em `images/car.jpg`.
2. Coloque o classificador em `cascades/cars.xml`.
3. Execute (a partir da raiz do repositório):
```bash
python src/detector_carros.py
```

## Como executar `src/detector_relogio.py`
1. Coloque uma imagem com relógios em `images/clock.jpg`.
2. Coloque o classificador em `cascades/clocks.xml`.
3. Execute (a partir da raiz do repositório):
```bash
python src/detector_relogio.py
```

## Como executar `src/Detector_Face_Dlib.py`
1. Coloque uma imagem com rostos em `images/people2.jpg`.
2. Execute (a partir da raiz do repositório):
```bash
python src/Detector_Face_Dlib.py
```

## Como executar `src/Detector_Face_CNN.py`
1. Coloque uma imagem com rostos em `images/people2.jpg`.
2. Coloque o modelo em `Weights/mmod_human_face_detector.dat`.
3. Execute (a partir da raiz do repositório):
```bash
python src/Detector_Face_CNN.py
```

## Como executar `src/Camera_Face.py`
1. Coloque o classificador em `cascades/haarcascade_frontalface_default.xml`.
2. Certifique-se de ter uma webcam conectada.
3. Execute (a partir da raiz do repositório):
```bash
python src/Camera_Face.py
```
4. Pressione `q` para fechar a janela do vídeo.
