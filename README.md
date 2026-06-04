# Visual Camera - MediaPipe Monkey Detector 🐒

Bu proje, MediaPipe kullanarak el ve yüz takibi yapan ve kullanıcının hareketlerine göre (el kaldırma, kaş çatma, eli çeneye/ağza götürme) OpenCV penceresinde eğlenceli maymun görselleri gösteren akıllı bir kamera uygulamasıdır.

## Özellikler

*   **El Kaldırma Algılama:** Elinizi kaldırdığınızda, sağ üst köşede el işareti yapan mutlu maymun görseli belirir (`Monkey.jpg`).
*   **Kaş Çatma Algılama:** Kaşlarınızı çattığınızda (kaşlar arası mesafe daraldığında), sinirli/kolları bağlı maymun görseli belirir (`indir.jpg`).
*   **Düşünceli Durum Algılama:** Herhangi bir parmak ucunuzu çene veya ağız bölgenize yaklaştırdığınızda, düşünen maymun görseli belirir (`monke_d.jpg`).
*   **Resim İçinde Resim (PiP):** Canlı kamera yayınınız kesilmez; algılanan maymun görselleri ekranın sağ üst köşesinde pürüzsüzce yerleştirilir.
*   **HD ve Dinamik Pencere:** Kamera görüntüsü varsayılan olarak HD (1280x720) çözünürlüğünde başlar ve pencere serbestçe yeniden boyutlandırılabilir (tam ekran yapılabilir).

## Gereksinimler

> [!WARNING]
> MediaPipe kütüphanesi Windows üzerinde henüz **Python 3.13** sürümünü desteklememektedir. Bu nedenle projenin **Python 3.12** ile çalıştırılması gerekmektedir.

## Kurulum ve Çalıştırma

1.  **Depoyu Klonlayın veya İndirin:**
    ```bash
    git clone https://github.com/3rvaa/visualcamera.git
    cd visualcamera
    ```

2.  **Python 3.12 ile Sanal Ortam Oluşturun:**
    ```bash
    py -3.12 -m venv .venv
    .venv\Scripts\activate
    ```

3.  **Bağımlılıkları Yükleyin:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Uygulamayı Başlatın:**
    ```bash
    cd KAMERAA
    python kamera-1.py
    ```

Programı kapatmak için kamera penceresi aktifken klavyeden **`q`** tuşuna basmanız yeterlidir.
