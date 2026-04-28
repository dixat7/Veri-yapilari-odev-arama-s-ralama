# Veri Yapıları ve Algoritmaları: Temel Arama ve Sıralama 🚀

Bu depo, bilgisayar bilimlerinin temel taşları olan **Arama (Search)** ve **Sıralama (Sort)** algoritmalarının Python ile yazılmış anlaşılır ve temiz bir implementasyonunu içerir. `VeriYapilari` adında yardımcı bir sınıf (helper class) kullanılarak algoritmalar statik metotlar halinde gruplandırılmıştır.

Geliştirme ve test süreçlerini hızlandırmak amacıyla, terminal üzerinden manuel girdi (input) almak yerine test verileri doğrudan koda gömülü (hardcoded) olarak tanımlanmıştır. Test senaryosu, Beşiktaş'ın (Karakartal'ın) yıldız futbolcularının forma numaraları üzerinden kurgulanmıştır. 🦅

---

## 📋 Proje İçeriği

Bu projede aşağıdaki algoritmaların Python implementasyonları bulunmaktadır:

### 🔍 Arama Algoritmaları (Search Algorithms)
* **Linear Search (Doğrusal Arama):** Diziyi baştan sona tek tek tarayarak aranan elemanı bulur. Sırasız dizilerde kullanılabilir.
* **Binary Search (İkili Arama):** Sıralı bir dizide aranan elemanı bulmak için aralığı her adımda ikiye böler. Büyük veri setlerinde çok hızlıdır ancak dizinin *mutlaka sıralı* olmasını gerektirir.

### 📊 Sıralama Algoritmaları (Sorting Algorithms)
* **Bubble Sort (Kabarcık Sıralaması):** Yanyana olan elemanları karşılaştırır ve eğer yanlış sıradalarsa yerlerini değiştirir (Swap).
* **Selection Sort (Seçmeli Sıralama):** Her adımda dizideki en küçük elemanı bulur ve onu henüz sıralanmamış kısmın en başına yerleştirir.
* **Insertion Sort (Araya Sokma Sıralaması):** Elemanları tek tek ele alır ve daha önce sıralanmış olan alt dizideki doğru pozisyonuna yerleştirir. Neredeyse sıralı dizilerde oldukça verimlidir.
* **Quick Sort (Hızlı Sıralama):** Böl ve Yönet (Divide and Conquer) mantığıyla çalışır. Bir pivot eleman seçer; küçükleri sola, büyükleri sağa ayırarak rekürsif (özyineli) şekilde kendini çağırır.

---

## ⏱️ Zaman Karmaşıklığı (Time Complexity) Tablosu

Algoritmaların performans analizini aşağıdaki tablodan inceleyebilirsiniz:

| Algoritma | En İyi Durum (Best Case) | Ortalama (Average) | En Kötü Durum (Worst Case) |
| :--- | :--- | :--- | :--- |
| **Linear Search** | O(1) | O(n) | O(n) |
| **Binary Search** | O(1) | O(log n) | O(log n) |
| **Bubble Sort** | O(n) | O(n²) | O(n²) |
| **Selection Sort** | O(n²) | O(n²) | O(n²) |
| **Insertion Sort** | O(n) | O(n²) | O(n²) |
| **Quick Sort** | O(n log n) | O(n log n) | O(n²) |

---

## ⚙️ Kurulum ve Kullanım

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyebilirsiniz. 

1. Bu depoyu bilgisayarınıza klonlayın:
   ```bash
   git clone [https://github.com/KULLANICI_ADIN/REPO_ADIN.git](https://github.com/KULLANICI_ADIN/REPO_ADIN.git)
