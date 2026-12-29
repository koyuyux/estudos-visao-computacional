import cv2
import dlib


imagem = cv2.imread('images/people2.jpg')
detector_face_cnn = dlib.cnn_face_detection_model_v1('Weights/mmod_human_face_detector.dat')
imagem_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
detecoes = detector_face_cnn(imagem_cinza, 1)
for face in detecoes:
    x1, y1, x2, y2, c = (face.rect.left(), face.rect.top(), face.rect.right(), face.rect.bottom(), face.confidence)
    print(f"Confiança da detecção:{c:.2f}")
    cv2.rectangle(imagem, (x1, y1), (x2, y2), (0, 255, 255), 2)
cv2.imshow("Imagem com Detecções", imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()
