import cv2
import numpy as np

resim = cv2.imread("cocukBayrami.jpeg")

kesit = resim[100:150, 100:150].copy()
kesit[:,:] = (255,122,255)

resim[0:50,0:50] = kesit
cv2.imshow("Resim", resim)

cv2.waitKey(0)
cv2.destroyAllWindows()