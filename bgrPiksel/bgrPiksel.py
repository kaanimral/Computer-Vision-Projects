import cv2
import numpy as np

kurtResmi = cv2.imread("kurt.jpg")

cv2.imshow("Kurt Resmi", kurtResmi)
print(kurtResmi[0,0])
print("kurt:", kurtResmi.size)
print("kurt: "+ str(kurtResmi.size))

cv2.waitKey(0)
cv2.destroyAllWindows()