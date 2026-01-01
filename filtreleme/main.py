import cv2
import numpy as np

resim = cv2.imread("qr.png")

cv2.imshow("orjinal resim", resim)

meanFilter = cv2.blur(resim,(3,3))
meanFilter2 = cv2.blur(resim,(5,5))
meanFilter3 = cv2.blur(resim,(7,7))
cv2.imshow("meanFilter", meanFilter)
cv2.imshow("meanFilter2", meanFilter2)
cv2.imshow("meanFilter3", meanFilter3)

medianFilter = cv2.medianBlur(resim,3)
medianFilter2 = cv2.medianBlur(resim,5)
medianFilter3 = cv2.medianBlur(resim,7)
cv2.imshow("medianFilter", medianFilter)
cv2.imshow("medianFilter2", medianFilter2)
cv2.imshow("medianFilter3", medianFilter3)

GaussianBlur = cv2.GaussianBlur(resim,(3,3),0)
GaussianBlur2 = cv2.GaussianBlur(resim,(5,5),0)
GaussianBlur3 = cv2.GaussianBlur(resim,(7,7),0)
cv2.imshow("gauss Filter", GaussianBlur)
cv2.imshow("gauss Filter2", GaussianBlur2)
cv2.imshow("gauss Filter3", GaussianBlur3)
cv2.waitKey(0)
cv2.destroyAllWindows()