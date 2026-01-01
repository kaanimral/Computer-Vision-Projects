import cv2
import numpy as np


resim = cv2.imread("resim.png")

ikiKatBuyuk = cv2.pyrUp(resim)

ikiKatKucuk = cv2.pyrDown(resim)
cv2.imshow("iki kat Buyuk", ikiKatBuyuk)
cv2.imshow(" ", resim)

cv2.imshow("", ikiKatKucuk)

cv2.waitKey(0)
cv2.destroyAllWindows()