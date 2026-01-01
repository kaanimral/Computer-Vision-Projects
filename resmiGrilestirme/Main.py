import cv2
import numpy as np

resim = cv2.imread("nataliePortman.webp")
resimGri = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)
yukseklik,genislik,kanalSayisi = resim.shape
yukseklik2,genislik2 = resimGri.shape

print("orjinal:",yukseklik,genislik,kanalSayisi)
print("grilesmis:",yukseklik2,genislik2)


cv2.waitKey(0)
cv2.destroyAllWindows()

