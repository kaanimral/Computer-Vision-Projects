import cv2
import numpy as np

foto = cv2.imread("resim.png",0)

cv2.imshow("resiimm", foto)

cv2.imwrite("yenisiyahbeyaz.png", foto)

foto2 = cv2.imread("kusResmi.png")
foto3 = cv2.imread("kusResmi.png", 0)
cv2.imshow("Kus", foto3)

print(foto2)
print(foto3.size)
print(foto3.shape)
print(foto2.size)
print(foto2.dtype) 
print(foto2.shape)

cv2.waitKey(0)
cv2.destroyAllWindows