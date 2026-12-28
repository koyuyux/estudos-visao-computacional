import cv2

imagem = cv2.imread('images/car.jpg')
print(imagem.shape)
imagem_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
detector_carros = cv2.CascadeClassifier('cascades/cars.xml')
detccoes = detector_carros.detectMultiScale(imagem_cinza, scaleFactor=1.010, minNeighbors=3)
for x, y, w, z in detccoes:
    print(w, z)
    cv2.rectangle(imagem, (x, y), (x + w, y + z), (255, 255, 255), 1)

cv2.imshow('imagem com retangulo', imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()
