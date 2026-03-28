import cv2
import numpy as np
import os

# --- AYARLAR ---
dosya_yolu = 'y_fotografi.jpg'  # Gösterilecek fotoğrafın adı
box_size = 250                 # Yeşil karenin büyüklüğü (Oldukça büyük yaptık)
sensitivity = 2000             # Hassasiyet (Düşerse daha kolay algılar)

# Kamerayı başlat
cap = cv2.VideoCapture(0)

# Fotoğrafı yükle
if os.path.exists(dosya_yolu):
    overlay_image = cv2.imread(dosya_yolu)
    overlay_image = cv2.resize(overlay_image, (box_size, box_size))
else:
    print(f"HATA: '{dosya_yolu}' bulunamadı!")
    overlay_image = np.zeros((box_size, box_size, 3), dtype=np.uint8)
    cv2.putText(overlay_image, "RESIM YOK", (50, box_size//2), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

# Arka plan çıkarıcı
fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=False)

while True:
    ret, frame = cap.read()
    if not ret: break
    
    frame = cv2.flip(frame, 1) # Aynalama
    h, w, _ = frame.shape

    # Hareket algılama maskesi
    fgmask = fgbg.apply(frame)
    kernel = np.ones((5,5), np.uint8)
    fgmask = cv2.morphologyEx(fgmask, cv2.MORPH_OPEN, kernel)

    # --- TEK KARENİN KONUMU (Ekranın Tam Ortası) ---
    # Kareyi ekranın ortasına yerleştiriyoruz
    x1 = (w // 2) - (box_size // 2)
    y1 = (h // 2) - (box_size // 2)
    x2 = x1 + box_size
    y2 = y1 + box_size

    # Kare içindeki hareket miktarını ölç
    roi = fgmask[y1:y2, x1:x2]
    score = np.sum(roi) / 255

    # Görselleştirme
    # Eğer kare dolarsa KIRMIZI, boşsa YEŞİL çiz
    color = (0, 0, 255) if score > sensitivity else (0, 255, 0)
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 4)

    # --- AKSİYON ---
    if score > sensitivity:
        # Eğer kareye bir şey girerse, fotoğrafı sağ üst köşede göster
        frame[20:20+box_size, w-box_size-20:w-20] = overlay_image
        cv2.putText(frame, "HEDEF BULUNDU!", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    cv2.putText(frame, "Nesneyi/Elini karenin icine getir", (10, h-20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

    cv2.imshow('Tek Kare Takip', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()