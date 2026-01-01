import cv2
import numpy as np

resim = np.zeros((512,768,3),dtype="uint8")

cv2.line(resim,(400,350),(200,350),(255,0,0), 4)

cv2.circle(resim,(75,75),50,(0,0,255),6)

cv2.putText(resim,"ELIF IMRAL", (10,335),cv2.FONT_HERSHEY_COMPLEX,4,(0,255,0),2)

cv2.imshow("pencere", resim)
cv2.waitKey()
cv2.destroyAllWindows()