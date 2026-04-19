# Python Arama ve Sıralama Algoritmaları Kütüphanesi 🚀

Bu proje, bilgisayar bilimlerinin temelini oluşturan **arama (search)** ve **sıralama (sort)** algoritmalarının Python programlama dili ile nesne yönelimli (OOP) olarak nasıl uygulanacağını göstermek amacıyla hazırlanmıştır. Proje, algoritmaların çalışma mantığını anlamak ve performans farklarını görmek isteyenler için bir rehber niteliğindedir.

## 📖 Proje Açıklaması
Bu kütüphane, içerisindeki `VeriYapilari` sınıfı aracılığıyla yaygın olarak kullanılan algoritmaları tek bir çatı altında toplar. Metodlar, orijinal veriyi koruyacak şekilde (`copy()` kullanılarak) tasarlanmış ve statik (`@staticmethod`) olarak tanımlanmıştır. Test senaryosunda, algoritmaların pratik bir örneği olarak futbolcu forma numaraları kullanılarak arama ve sıralama işlemleri gerçekleştirilmiştir.

---

## 🧠 Algoritmaların Çalışma Mantığı

### 🔍 Arama Algoritmaları
* **Linear Search (Doğrusal Arama):** Dizi içerisindeki elemanları baştan başlayarak sırayla tek tek kontrol eder. Aranan eleman bulunana kadar veya dizi bitene kadar işlem devam eder. Sırasız dizilerde kullanılabilir.
* **Binary Search (İkili Arama):** Sadece **sıralı** dizilerde çalışır. Dizinin ortasındaki elemana bakar; eğer aranan sayı ortadaki sayıdan büyükse sol tarafı atıp sağ tarafta aramaya devam eder. Bu işlemi aranan sayıyı bulana kadar diziyi sürekli ikiye bölerek tekrarlar.

### 📊 Sıralama Algoritmaları
* **Bubble Sort (Kabarcık Sıralaması):** Yan yana duran her iki elemanı karşılaştırır. Eğer soldaki eleman sağdakinden büyükse yerlerini değiştirir. Her tam turda en büyük eleman dizinin en sonuna "kabarcık" gibi yükselir.
* **Selection Sort (Seçmeli Sıralama):** Dizideki en küçük elemanı bulur ve dizinin başındaki eleman ile yer değiştirir. Daha sonra ikinci en küçük elemanı bulup ikinci sıraya koyar ve bu şekilde tüm dizi sıralanana kadar devam eder.
* **Insertion Sort (Araya Sokma Sıralaması):** Elimizde iskambil kağıtlarını sıralar gibi çalışır. Her elemanı tek tek alır ve kendinden önceki sıralanmış kısmın içinde olması gereken doğru yere yerleştirir (kaydırarak araya sokar).
* **Quick Sort (Hızlı Sıralama):** Diziden bir "pivot" (merkez) eleman seçer. Pivot'tan küçük olanları sol tarafa, büyük olanları sağ tarafa atar. Daha sonra sağ ve sol parçalar için aynı işlemi kendi içlerinde tekrar eder (Böl ve Yönet / Divide and Conquer mantığı).

---

## ⏱️ Big-O (Zaman Karmaşıklıkları) ve Karşılaştırma

Aşağıdaki tabloda, algoritmaların performansını ölçen Zaman Karmaşıklığı (Time Complexity) değerleri listelenmiştir:

| Algoritma | En İyi Durum (Best Case) | Ortalama Durum (Average) | En Kötü Durum (Worst Case) | Kullanım Senaryosu / Notlar |
| :--- | :---: | :---: | :---: | :--- |
| **Linear Search** | O(1) | O(n) | O(n) | Dizi sırasızsa veya çok küçükse kullanılır. |
| **Binary Search** | O(1) | O(log n) | O(log n) | Büyük ve kesinlikle **sıralı** veri setlerinde idealdir. |
| **Bubble Sort** | O(n) | O(n²) | O(n²) | Sadece eğitim amaçlıdır, büyük verilerde çok yavaştır. |
| **Selection Sort**| O(n²) | O(n²) | O(n²) | Veri yazma maliyetinin yüksek olduğu durumlarda kullanılabilir. |
| **Insertion Sort**| O(n) | O(n²) | O(n²) | Veri seti küçükse veya zaten "neredeyse sıralıysa" çok hızlıdır. |
| **Quick Sort** | O(n log n) | O(n log n) | O(n²) | Gerçek dünya projelerinde en çok tercih edilen, en hızlı algoritmalardan biridir. |

---

## ⚙️ Kodlar Nasıl Çalıştırılır?

Bu projeyi kendi bilgisayarında çalıştırmak oldukça basittir. Herhangi bir dış kütüphane gerektirmez, sadece standart Python kurulumu yeterlidir.

1. **Projeyi Bilgisayarına İndir (Clone):**
   ```bash
   git clone [https://github.com/KULLANICI_ADIN/repository-adin.git](https://github.com/KULLANICI_ADIN/repository-adin.git)
   cd repository-adin
