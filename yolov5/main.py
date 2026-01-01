import cv2
from ultralytics import YOLO

# 1. Modeli Yükle 
# YOLOv10n.pt dosyasını otomatik indirecek
model = YOLO("yolov10n.pt") 

# 2. Kamerayı Başlat
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Kamera bulunamadı!")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 3. Tahmin Yap (Inference)
    # YOLOv10'da ek bir NMS ayarı yapmana gerek yok, mimari gereği kendi halleder.
    results = model.predict(frame, conf=0.25)

    # 4. Sonuçları Görüntüye Çiz
    # results[0] diyerek listenin ilk elemanını alıyoruz ve plot() ile çiziyoruz.
    annotated_frame = results[0].plot()

    # 5. Göster
    cv2.imshow("YOLOv10 Nesne Tespiti", annotated_frame)

    # 'q' ile çıkış
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()