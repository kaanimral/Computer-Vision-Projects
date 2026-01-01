import cv2
import numpy as np

image = cv2.imread("image.png")
kernel = np.ones((5,5), np.uint8)

dilation = cv2.dilate(image,kernel,iterations=1)

erosion1 = cv2.erode(image, kernel,iterations=1)

cv2.imshow("orjinal", image)
cv2.imshow("erode", erosion1)
cv2.imshow("dilate", dilation)

dilation2 = cv2.dilate(erosion1, kernel, iterations=1)
cv2.imshow("dilate2", dilation2)

opening = cv2.morphologyEx(image,cv2.MORPH_OPEN, kernel)
closing = cv2.morphologyEx(image,cv2.MORPH_CLOSE, kernel)
gradien = cv2.morphologyEx(image,cv2.MORPH_GRADIENT, kernel)
blackhat = cv2.morphologyEx(image, cv2.MORPH_BLACKHAT, kernel)

cv2.imshow("opening", opening)
cv2.imshow("closing", closing)
cv2.imshow("gradient", gradien)
cv2.imshow("blackhat", blackhat)


cv2.waitKey(0)
cv2.destroyAllWindows()


