import cv2

detector_facial = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

imagem = cv2.imread('images/people1.jpg')
if imagem is None:
    raise FileNotFoundError("Imagem não encontrada. Coloque uma foto com rostos em 'images/people1.jpg'.")

print(imagem.shape)
imagem = cv2.resize(imagem, (500, 400))
cv2.imshow('imagem 1 redimensionada', imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(500 * 400 * 300)

imagem_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
cv2.imshow('imagem 1 cinza', imagem_cinza)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(imagem_cinza.shape)

detccoes = detector_facial.detectMultiScale(imagem_cinza, scaleFactor=1.1)
print(detccoes)
print(len(detccoes))
for x, y, w, z in detccoes:
    cv2.rectangle(imagem, (x, y), (x + w, y + z), (255, 255, 255), 2)
cv2.imshow('imagem 1 com retangulo', imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()


imagem2 = cv2.imread('images/people2.jpg')
if imagem2 is None:
    raise FileNotFoundError("Imagem não encontrada. Coloque uma foto com rostos em 'images/people2.jpg'.")

print(imagem2.shape)
imagem2_cinza = cv2.cvtColor(imagem2, cv2.COLOR_BGR2GRAY)
detccoes = detector_facial.detectMultiScale(imagem2_cinza, scaleFactor=1.1, minNeighbors=3, minSize=(40, 40))
for x, y, w, z in detccoes:
    print(w, z)
    cv2.rectangle(imagem2, (x, y), (x + w, y + z), (255, 255, 255), 2)
cv2.imshow('imagem 2 com retangulo', imagem2)
cv2.waitKey(0)
cv2.destroyAllWindows()
