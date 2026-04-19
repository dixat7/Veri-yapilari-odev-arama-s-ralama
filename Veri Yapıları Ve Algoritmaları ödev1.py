class VeriYapilari:
    """
    Temel Arama ve Sıralama algoritmalarını içeren yardımcı sınıf.
    """

    # ==========================================
    #           ARAMA ALGORİTMALARI
    # ==========================================

    @staticmethod
    def linear_search(dizi, aranan):
        """
        Doğrusal Arama: Diziyi baştan sona tek tek kontrol eder.
        Zaman Karmaşıklığı: O(n)
        """
        for i in range(len(dizi)):
            if dizi[i] == aranan:
                return i  # Aranan elemanın indeksini döndür
        return -1  # Bulunamazsa -1 döndür

    @staticmethod
    def binary_search(dizi, aranan):
        """
        İkili Arama: Dizi MUTLAKA SIRALI olmalıdır. Ortaya bakıp aralığı yarıya indirir.
        Zaman Karmaşıklığı: O(log n)
        """
        sol = 0
        sag = len(dizi) - 1

        while sol <= sag:
            orta = (sol + sag) // 2
            
            if dizi[orta] == aranan:
                return orta
            elif dizi[orta] < aranan:
                sol = orta + 1  # Sağ yarıya geç
            else:
                sag = orta - 1  # Sol yarıya geç
                
        return -1

    # ==========================================
    #          SIRALAMA ALGORİTMALARI
    # ==========================================

    @staticmethod
    def bubble_sort(dizi):
        """
        Kabarcık Sıralaması: Yanyana olan elemanları karşılaştırıp yer değiştirir.
        Zaman Karmaşıklığı: O(n^2)
        """
        arr = dizi.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    # Python'da kolay yer değiştirme (Swap)
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

    @staticmethod
    def selection_sort(dizi):
        """
        Seçmeli Sıralama: Her adımda kalan dizideki en küçük elemanı bulup başa atar.
        Zaman Karmaşıklığı: O(n^2)
        """
        arr = dizi.copy()
        n = len(arr)
        for i in range(n):
            min_indeks = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_indeks]:
                    min_indeks = j
            arr[i], arr[min_indeks] = arr[min_indeks], arr[i]
        return arr

    @staticmethod
    def insertion_sort(dizi):
        """
        Araya Sokma Sıralaması: Elemanları tek tek alıp doğru pozisyona yerleştirir. 
        Zaman Karmaşıklığı: O(n^2) (Ancak neredeyse sıralı dizilerde çok hızlıdır)
        """
        arr = dizi.copy()
        for i in range(1, len(arr)):
            anahtar = arr[i]
            j = i - 1
            while j >= 0 and anahtar < arr[j]:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = anahtar
        return arr

    @staticmethod
    def quick_sort(dizi):
        """
        Hızlı Sıralama: Bir 'pivot' seçer, küçükleri sola, büyükleri sağa atar. (Böl ve Yönet)
        Zaman Karmaşıklığı: Ortalama O(n log n)
        """
        if len(dizi) <= 1:
            return dizi
        else:
            pivot = dizi[len(dizi) // 2] # Ortadaki elemanı pivot seçiyoruz
            sol = [x for x in dizi if x < pivot]
            orta = [x for x in dizi if x == pivot]
            sag = [x for x in dizi if x > pivot]
            
            return VeriYapilari.quick_sort(sol) + orta + VeriYapilari.quick_sort(sag)

# ==========================================
# TEST VE ÇALIŞTIRMA BÖLÜMÜ
# ==========================================
if __name__ == "__main__":
    algoritmalar = VeriYapilari()

    # Beşiktaş forması giyen bazı futbolcuların forma numaraları
    # Sırasıyla: Semih(90), Gedson(83), Rafa Silva(27), Immobile(17), Mert(34), Necip(20)
    forma_numaralari = [90, 83, 27, 17, 34, 20]
    
    print("--- SIRALAMA ALGORİTMALARI TESTİ ---")
    print(f"Orijinal Dizi: {forma_numaralari}\n")

    print(f"1. Bubble Sort Sonucu:    {algoritmalar.bubble_sort(forma_numaralari)}")
    print(f"2. Selection Sort Sonucu: {algoritmalar.selection_sort(forma_numaralari)}")
    print(f"3. Insertion Sort Sonucu: {algoritmalar.insertion_sort(forma_numaralari)}")
    
    sirali_dizi = algoritmalar.quick_sort(forma_numaralari)
    print(f"4. Quick Sort Sonucu:     {sirali_dizi}\n")


    print("--- ARAMA ALGORİTMALARI TESTİ ---")
    aranan_numara = 27 # Rafa Silva'nın numarası
    
    # Linear Search için sırasız diziyi kullanabiliriz
    l_indeks = algoritmalar.linear_search(forma_numaralari, aranan_numara)
    print(f"Linear Search: {aranan_numara} numarası orijinal dizide {l_indeks}. indekste bulundu.")

    # Binary Search için dizinin SIRALI olması şarttır
    b_indeks = algoritmalar.binary_search(sirali_dizi, aranan_numara)
    print(f"Binary Search: {aranan_numara} numarası sıralı dizide {b_indeks}. indekste bulundu.")