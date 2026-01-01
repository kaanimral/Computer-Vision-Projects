import cv2
import numpy as np

resim = cv2.imread("hababamSinifi.jpeg")
 
cv2.rectangle(resim, (120,95),(190,20),(0,0,255),3)

cv2.imshow("fotograf", resim)



cv2.waitKey(0)
cv2.destroyAllWindows()