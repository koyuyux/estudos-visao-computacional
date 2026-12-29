import dlib
import cv2

imagem = cv2.imread('images/people2.jpg')
cv2.imshow("Imagem Original", imagem)
detector_face_hog = dlib.get_frontal_face_detector()
imagem_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
detecoes = detector_face_hog(imagem_cinza, 2)
print(len(detecoes))
for face in detecoes:
    x1 = face.left()
    y1 = face.top()
    x2 = face.right()
    y2 = face.bottom()
    cv2.rectangle(imagem, (x1, y1), (x2, y2), (0, 255, 255), 2)
cv2.imshow("Imagem com Detecções", imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()
