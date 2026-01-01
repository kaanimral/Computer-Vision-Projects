import cv2
import numpy as np

resim = cv2.imread("cocukBayrami.jpeg")

resim[:,:, 0] = 0

cv2.imshow("dosya", resim)

cv2.waitKey(0)
cv2.destroyAllWindows