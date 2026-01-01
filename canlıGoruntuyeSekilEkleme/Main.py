import cv2
import numpy as np

kamera = cv2.VideoCapture(0)

while(True):
    ret,goruntu = kamera.read()
    cv2.rectangle(goruntu,(100,100),(200,200),(25,36,98),3)
    cv2.putText(goruntu,"Elif Imral",(10,100), cv2.FONT_HERSHEY_COMPLEX,3,(255,0,0),3) 
    cv2.line(goruntu,(0,0),(100,100), (0,0,255), 3)

    cv2.imshow("goruntu", goruntu)
    
   

    if cv2.waitKey(17) & 0xFF == ord('q'):
        break

kamera.release
cv2.destroyAllWindows()