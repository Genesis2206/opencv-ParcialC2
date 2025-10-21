import cv2

# === 1. Cargar y mostrar una imagen ===
# img = cv2.imread('Rostros.jpg')
# cv2.imshow('Imagen original', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# === 2. Convertir a escala de grises ===
# img = cv2.imread('Rostros.jpg')
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# cv2.imshow('Escala de grises', gray)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# === 3. Aplicar desenfoque Gaussiano ===
# img = cv2.imread('Rostros.jpg')
# blur = cv2.GaussianBlur(img, (7, 7), 0)
# cv2.imshow('Desenfoque Gaussiano', blur)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# === 4. Detección de bordes con Canny ===
# img = cv2.imread('Rostros.jpg')
# edges = cv2.Canny(img, 100, 200)
# cv2.imshow('Bordes detectados', edges)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# === 5. Detección de rostros con Haar Cascade ===
#face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
#img = cv2.imread('Rostros.jpg')
#gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#faces = face_cascade.detectMultiScale(gray, 1.1, 4)

#for (x, y, w, h) in faces:
  #   cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

#cv2.imshow('Detección de rostros', img)
#cv2.waitKey(0)
#cv2.destroyAllWindows()
