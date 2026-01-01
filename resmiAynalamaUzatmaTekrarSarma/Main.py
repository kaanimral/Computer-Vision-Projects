import cv2
import numpy as np

resim = cv2.imread("foto.webp")


sarilanResim = cv2.copyMakeBorder(resim,50,50,50,50, cv2.BORDER_CONSTANT,value=(250,250,0))
cv2.imshow("Fotoğraf", sarilanResim)
cv2.waitKey(0)

aynalananResim = cv2.copyMakeBorder(resim,150,150,150,150, cv2.BORDER_REFLECT)
cv2.imshow("Fotoğraf", aynalananResim)
cv2.waitKey(0)

uzatilanResim = cv2.copyMakeBorder(resim, 150,150,150,150, cv2.BORDER_REPLICATE)
cv2.imshow("Fotoğraf", uzatilanResim)
cv2.waitKey(0)

tekrarResim = cv2.copyMakeBorder(resim, 150,150,150,150, cv2.BORDER_WRAP)
cv2.imshow("Fotoğraf", tekrarResim)


cv2.waitKey(0)
cv2.destroyAllWindows()