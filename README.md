# BLM101_25360859058_HaticeReyyanAkin
# 4. Proje - Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü

* **Öğrenci Adı Soyadı:** Hatice Reyyan AKIN
* **Öğrenci Numarası:** 25360859058
* **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
* **Proje Konusu:** 4. Proje - Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü

---

## Projenin Amacı
Kodumun amacı mini bir CPU simülasyonu yapmaktır. Bunun için öncelikle simülasyonda kullanacağım ve matematiksel işlem yapacağım komutları tanımladım. Bunlar `LOAD`, `ADD`, `SUB` ve `MUL` komutlarıdır. `HALT` komutunu bu listeye eklemedim; çünkü onunla herhangi bir hesaplama işlemi yapmayacağım, o sadece programı durdurma komutumuzdur.

---

## Kurulum ve Çalıştırma
* **Gereksinimler:** Bilgisayarınızda **Python 3.x** kurulu olmalıdır (Harici bir kütüphane kurulumu gerekmez).
* **Çalıştırma Adımları:**
  1. Repoyu bilgisayarınıza indirin veya klonlayın:
     ```bash
     git clone [https://github.com/reyyanakn/BLM101_25360859058_HaticeReyyanAkin.git](https://github.com/reyyanakn/BLM101_25360859058_HaticeReyyanAkin.git)
     ```
  2. Terminal veya komut istemcisinde projenin ana dizinine girip `src` klasörü altındaki Python dosyasını çalıştırın:
     ```bash
     python src/cpu_simulator.py
     ```
  3. Ekrandaki yönlendirmelere göre komutlarınızı girin ve simülasyonu başlatmak için `HALT` yazın.

---

## Proje Mimarisi ve Algoritmik Mantık
Proje modüler bir yapıda tasarlanmış olup aşağıdaki fonksiyonlardan oluşmaktadır:

### 1. `komut_gecerli_mi(girilen_komut)`
`def` ile komutların geçerli olup olmadığını kontrol eden bir fonksiyon yapısı kurdum. Burada `split()` ile kullanıcıdan gelen metni boşluktan böldüm ve parçalara ayırdım. İlk parçanın işlem kodunu, ikinci parçanın ise sayıyı belirttiğini tanımladım:
* `if` bloğu ile `HALT` komutunun yanında sayı olmamasını sağladım ve bu komut için liste uzunluğunun `1` olması gerektiğini belirttim.
* Diğer komutlar için liste uzunluğunun `2` olmasını; ilk parçanın geçerli bir işlem, ikinci parçanın ise sayı olmasını şart koştum.
* Kullanıcının negatif bir tam sayı girmesi durumunda programın sorun yaşamaması için `startswith("-")` ve `isdigit()` kullanarak `-` işaretinden sonraki kısmın rakamlardan oluşup oluşmadığını kontrol ettim.
* Eğer kullanıcı pozitif sayı girerse de yine `isdigit()` ile tüm karakterlerin rakam olup olmadığını denetledim.

### 2. `komutlari_al()`
`komutlari_al()` fonksiyonu ile kullanıcı `HALT` yazana kadar komutları alıp ana bellek (RAM) görevi gören `komut_listesi` adlı listeye kaydediyoruz:
* Girilen komutların başındaki ve sonundaki gereksiz boşlukları `strip()` ile silip `upper()` ile büyük harfe çeviriyoruz.
* Eğer kullanıcı hiçbir şey yazmadan Enter tuşuna basarsa `"Bos komut giremezsiniz!"` şeklinde uyarı veriyoruz.
* Girilen komut `komut_gecerli_mi()` fonksiyonuna göre geçerli değilse `"Gecersiz komut!"` yazdırıyoruz.
* Komut geçerliyse `append()` ile komutu ana belleğe (RAM) ekliyoruz. Eğer `HALT` girilirse `break` ile komut alma döngüsünü sonlandırıyoruz ve geriye `komut_listesi` dizisini döndürüyoruz.

### 3. Makine Döngüsü Fonksiyonları (`fetch`, `decode`, `execute`)
Ana belleğe yüklenen komutlar sırasıyla makine döngüsünün üç aşamasından geçer:
* **`fetch(komut_listesi, pc)`**: Program Sayacının (`PC`) gösterdiği bellek adresindeki komutu alıp Komut Yazmacına (`IR`) yerleştiriyoruz ve bir sonraki adıma hazır olmak için `PC` değerini `1` artırıyoruz.
* **`decode(ir)`**: `IR` içindeki komutu `split()` ile işlem kodu (`islem`) ve sayı (`sayi`) olarak ikiye ayırıyoruz. `HALT` komutunun yanında sayı olmadığı için sayıyı `0` döndürüyoruz; diğer komutlarda ise metin halindeki sayıyı işlem yapabilmek için `int()` ile tam sayıya çeviriyoruz.
* **`execute(islem, sayi, acc)`**: Çözümlenen işleme göre Akümülatör (`ACC`) değerini güncelliyoruz. `LOAD` ile yeni sayıyı doğrudan `ACC` içine yüklüyoruz; `ADD`, `SUB` ve `MUL` komutlarıyla ise `ACC` içindeki mevcut değer üzerinden toplama, çıkarma ve çarpma işlemlerini yapıp yeni sonucu döndürüyoruz.

### 4. `cpu_calistir()`
Tüm simülasyonu yöneten ana fonksiyondur. İlk olarak `komutlari_al()` fonksiyonunu çağırarak komutları belleğe yüklüyoruz. Başlangıçta `pc = 0` ve `acc = 0` olarak ayarlıyoruz. `while pc < len(komut_listesi):` döngüsü ile bellekteki komutlar bitene veya `HALT` komutu gelene kadar sırasıyla `fetch`, `decode` ve `execute` adımlarını çalıştırıyoruz. Her adımın sonunda güncel `PC` ve `Akümülatör` değerlerini ekrana yazdırıyoruz; `HALT` komutu geldiğinde ise programı durduruyoruz.

---

## Örnek Çalışma Çıktısı

```text
Mini CPU Komut Girisi
Komutlar: LOAD X, ADD X, SUB X, MUL X, HALT
Bitirmek icin HALT yazin.

Komut girin: LOAD 10
Komut girin: ADD 5
Komut girin: MUL 2
Komut girin: SUB -4
Komut girin: HALT

Simulasyon Basliyor
Komut: LOAD 10 -> PC: 1 | Akumulator: 10
Komut: ADD 5 -> PC: 2 | Akumulator: 15
Komut: MUL 2 -> PC: 3 | Akumulator: 30
Komut: SUB -4 -> PC: 4 | Akumulator: 34
Komut: HALT -> PC: 5 | Akumulator: 34 (Program Durduruldu)
