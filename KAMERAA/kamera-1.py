import cv2
import math
import mediapipe as mp

# Standart MediaPipe tanımlamaları
mp_hands = mp.solutions.hands
mp_face_mesh = mp.solutions.face_mesh

hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# ... kodun geri kalan kısmı aynı kalacak ...

# ... kodun geri kalanı aynı kalacak ...

hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# Fotoğrafları yükleyelim (Klasörünüzde bu isimde resimler olmalı)
# Eğer resimler yüklenemezse programın çökmemesi için kontrol ekledik
try:
    img_el = cv2.imread("Monkey.jpg")
    img_kas = cv2.imread("indir.jpg")
    img_dus = cv2.imread("monke_d.jpg")
    if img_el is None or img_kas is None or img_dus is None:
        print("HATA: 'Monkey.jpg', 'indir.jpg' veya 'monke_d.jpg' dosyaları bulunamadı!")
except Exception as e:
    print("Resim yükleme hatası:", e)

# Kamerayı başlat
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Pencereyi oluştur ve serbestçe boyutlandırılabilir yap
cv2.namedWindow("Kamera Penceresi", cv2.WINDOW_NORMAL)

print("Uygulama başladı. Çıkmak için 'q' tuşuna basın.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Kamera okunamadı.")
        break

    # Görüntüyü yatayda aynala (daha doğal bir his için)
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    # MediaPipe RGB görüntüyle çalışır
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Tespitleri yap
    hand_results = hands.process(rgb_frame)
    face_results = face_mesh.process(rgb_frame)

    # Durum bayrakları
    el_kaldirildi = False
    kas_catildi = False
    dusunceli = False

    # 1. EL KONTROLÜ
    if hand_results.multi_hand_landmarks:
        for hand_landmarks in hand_results.multi_hand_landmarks:
            # Bilek (landmark 0) ve Orta Parmak Ucu (landmark 12) Y koordinatlarını kıyasla
            # Resim koordinatlarında Y yukarıdan aşağıya arttığı için, parmağın yukarda olması Y'sinin küçük olması demektir.
            bilek_y = hand_landmarks.landmark[0].y
            parmak_ucu_y = hand_landmarks.landmark[12].y

            # Eğer orta parmak ucu bilekten belirgin bir şekilde yukarıdaysa (el kaldırılmışsa)
            if parmak_ucu_y < bilek_y - 0.2:  
                el_kaldirildi = True

    # 2. KAŞ KONTROLÜ
    if face_results.multi_face_landmarks:
        for face_landmarks in face_results.multi_face_landmarks:
            # Sağ kaş içi (107) ve Sol kaş içi (336) noktaları arasındaki mesafeyi ölçelim
            # Kaşlar çatıldığında bu iki nokta birbirine yaklaşır.
            pt1 = face_landmarks.landmark[107]
            pt2 = face_landmarks.landmark[336]
            
            # İki nokta arasındaki piksel mesafesini hesapla
            mesafe = math.sqrt((pt1.x - pt2.x)**2 + (pt1.y - pt2.y)**2)
            
            # Bu eşik değeri (0.045) yüzün kameraya olan mesafesine göre değişebilir.
            # Kendinize göre kodu çalıştırıp optimize edebilirsiniz.
            if mesafe < 0.045:
                kas_catildi = True

    # 3. DÜŞÜNCELİ KONTROLÜ (Elin ağız veya çeneye yakın olması)
    if hand_results.multi_hand_landmarks and face_results.multi_face_landmarks:
        for hand_landmarks in hand_results.multi_hand_landmarks:
            for face_landmarks in face_results.multi_face_landmarks:
                mouth_center = face_landmarks.landmark[14]
                chin = face_landmarks.landmark[152]
                fingertips = [4, 8, 12, 16, 20]
                for tip_idx in fingertips:
                    tip = hand_landmarks.landmark[tip_idx]
                    dist_mouth = math.sqrt((tip.x - mouth_center.x)**2 + (tip.y - mouth_center.y)**2)
                    dist_chin = math.sqrt((tip.x - chin.x)**2 + (tip.y - chin.y)**2)
                    if dist_mouth < 0.07 or dist_chin < 0.07:
                        dusunceli = True
                        break

    # EKRANDA GÖSTERME MANTIĞI
    display_frame = frame.copy()

    # Şartlara göre görseli ekranda göster (Picture-in-Picture - daha büyük boyutlu)
    if el_kaldirildi and img_el is not None:
        # Maymun resmini sağ üst köşeye yerleştirilecek şekilde boyutlandır
        pip_size = min(250, h - 20, w - 20)
        img_el_resized = cv2.resize(img_el, (pip_size, pip_size))
        display_frame[10:10+pip_size, w - pip_size - 10 : w - 10] = img_el_resized
        
    elif dusunceli and img_dus is not None:
        # Maymun resmini sağ üst köşeye yerleştirilecek şekilde boyutlandır
        pip_size = min(250, h - 20, w - 20)
        img_dus_resized = cv2.resize(img_dus, (pip_size, pip_size))
        display_frame[10:10+pip_size, w - pip_size - 10 : w - 10] = img_dus_resized

    elif kas_catildi and img_kas is not None:
        # Maymun resmini sağ üst köşeye yerleştirilecek şekilde boyutlandır
        pip_size = min(250, h - 20, w - 20)
        img_kas_resized = cv2.resize(img_kas, (pip_size, pip_size))
        display_frame[10:10+pip_size, w - pip_size - 10 : w - 10] = img_kas_resized

    # Ana kamera görüntüsünü göster
    cv2.imshow("Kamera Penceresi", display_frame)

    # 'q' tuşuna basılırsa döngüden çık
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Temizlik
cap.release()
cv2.destroyAllWindows()