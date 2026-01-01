import cv2
import numpy as np

resim = cv2.imread("resim.webp")

resim[180:220,400:580,0] = 155
resim[180:220,400:580,1] = 155




cv2.imshow("Resim sekmesi", resim)



cv2.waitKey(0)
cv2.destroyAllWindows()
