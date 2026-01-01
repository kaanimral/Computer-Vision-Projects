import cv2
import numpy as np

image = cv2.imread("image.png")

ret, threshold1 = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)
ret, threshold2 = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY_INV)
ret, threshold3 = cv2.threshold(image,127,255,cv2.THRESH_TRUNC)
ret, threshold4 = cv2.threshold(image,127,255,cv2.THRESH_TOZERO)
ret, threshold5 = cv2.threshold(image,127,255,cv2.THRESH_TOZERO_INV)

cv2.imshow("orjinal", image)

cv2.imshow("thres1", threshold1)
cv2.imshow("thres2", threshold2)
cv2.imshow("thres3", threshold3)
cv2.imshow("thres4", threshold4)
cv2.imshow("thres5", threshold5)


cv2.waitKey(0)
cv2.destroyAllWindows()