import cv2

imagem = cv2.imread('images/clock.jpg')
print(imagem.shape)
imagem_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
detector_relogio = cv2.CascadeClassifier('cascades/clocks.xml')
detccoes = detector_relogio.detectMultiScale(imagem_cinza, scaleFactor=1.01, minNeighbors=10)
for x, y, w, z in detccoes:
    print(w,z)
    cv2.rectangle(imagem, (x, y), (x+w, y+z), (0, 256, 0), 2)

cv2.imshow('imagem com retangulo', imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()