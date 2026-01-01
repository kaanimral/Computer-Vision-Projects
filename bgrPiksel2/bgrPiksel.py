import cv2
import numpy as np

resim = cv2.imread("joker.webp")

resim[50,70] = [255,255,255]



for i in range(100):
    if(i > 50):
        resim[70,i] = [255,255,255]
cv2.imshow("resim",resim)

cv2.waitKey(0)
cv2.destroyAllWindows()