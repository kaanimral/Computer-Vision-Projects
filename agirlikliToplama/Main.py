import cv2
import numpy as np
resim1 = cv2.imread("emelSayin.jpg") #598 362
resim2 = cv2.imread("turkanSoray.jpeg") #249 202
resim2Guncel = cv2.copyMakeBorder(resim2, 80,80,175,174, cv2.BORDER_REFLECT)
cv2.imshow("resim", resim1)
cv2.imshow("resim2", resim2Guncel)

toplam = cv2.add(resim1, resim2Guncel)
cv2.imshow("foto", toplam)

agirlikliToplam = cv2.addWeighted(resim1,0.6,resim2Guncel,0.4,0)
cv2.imshow("foto2",agirlikliToplam)


cv2.waitKey(0)
cv2.destroyAllWindows()