# BLM101 - 4. Proje: Makine Dongusu ve Akumulator CPU Simulatoru
# Hatice Reyyan AKIN - 25360859058

# Desteklenen islemler listesi (yaninda sayi alan komutlar)
islemler = ["LOAD", "ADD", "SUB", "MUL"]


def komut_gecerli_mi(giris):
    # Kullanicinin girdigi metni bosluktan bolup parcalara ayiriyoruz
    parcalar = giris.split()

    # HALT tek basina yazilmalidir, yaninda sayi olmamali (liste uzunlugu 1 olmali)
    if parcalar[0] == "HALT":
        return len(parcalar) == 1

    # Diger komutlarda ilk parca gecerli bir islem olmali ve toplam 2 parca bulunmali
    if parcalar[0] in islemler and len(parcalar) == 2:
        sayi_kismi = parcalar[1]

        # Eger sayi eksi (-) ile basliyorsa, eksiden sonraki kismin rakam olup olmadigina bakiyoruz
        if sayi_kismi.startswith("-"):
            return sayi_kismi[1:].isdigit()

        # Pozitif sayi girildiyse tum karakterlerin rakam olup olmadigini kontrol ediyoruz
        return sayi_kismi.isdigit()

    # Yukaridaki kurallara uymayan her girisi gecersiz sayiyoruz
    return False


def komutlari_al():
    # Kullanicidan HALT yazana kadar komutlari alip ana bellek gorevi goren listeye kaydediyoruz
    komut_listesi = []
    print("Mini CPU Komut Girisi")
    print("Komutlar: LOAD X, ADD X, SUB X, MUL X, HALT")
    print("Bitirmek icin HALT yazin.\n")

    while True:
        # Girilen komutu alip basindaki/sonundaki bosluklari siliyoruz ve buyuk harfe ceviriyoruz
        giris = input("Komut girin: ").strip().upper()

        # Hicbir sey yazmadan Enter'a basilirsa uyari verip tekrar soruyoruz
        if giris == "":
            print("Bos komut giremezsiniz!")
            continue

        # Girilen komut kurala uygun degilse bellege eklemeden tekrar istiyoruz
        if not komut_gecerli_mi(giris):
            print("Gecersiz komut! ")
            continue

        # Gecerli komutu bellek listesine (RAM) ekliyoruz
        komut_listesi.append(giris)

        # HALT komutu girildiyse komut alma dongusunu bitiriyoruz
        if giris == "HALT":
            break

    return komut_listesi


def fetch(komut_listesi, pc):
    # 1. Asama (Fetch - Komutu Getir):
    # PC'nin gosterdigi adresteki komutu bellekten alip IR yazmacina koyuyoruz
    ir = komut_listesi[pc]
    # Bir sonraki adimda siradaki komuta gecmek icin pc'yi 1 artiriyoruz
    pc = pc + 1
    return ir, pc


def decode(ir):
    # 2. Asama (Decode - Komutu Coz):
    # IR icindeki komutu islem ve sayi olarak ikiye ayiriyoruz
    parcalar = ir.split()
    islem = parcalar[0]

    # HALT komutunun yaninda sayi olmadigi icin sayiyi 0 donduruyoruz
    if islem == "HALT":
        return islem, 0

    # Metin halindeki sayiyi matematiksel islem yapabilmek icin tam sayiya (int) ceviriyoruz
    sayi = int(parcalar[1])
    return islem, sayi


def execute(islem, sayi, acc):
    # 3. Asama (Execute - Komutu Yurut):
    # Cozumlenen isleme gore Akumulator (ACC) degerini guncelliyoruz 
    # HALT gelene kadar dongu tekrar Fetch aşamasına doner
    if islem == "LOAD":
        acc = sayi          # Eski degeri siler, yeni sayiyi ACC'ye yukler
    elif islem == "ADD":
        acc = acc + sayi    # ACC'deki mevcut degerin uzerine sayiyi ekler
    elif islem == "SUB":
        acc = acc - sayi    # ACC'deki mevcut degerden sayiyi cikarir
    elif islem == "MUL":
        acc = acc * sayi    # ACC'deki mevcut degeri sayi ile carpar
    return acc


def cpu_calistir():
    # Kullanicidan komutlari alip bellege yukluyoruz
    komut_listesi = komutlari_al()

    # pc ve acc'nin baslangic degerlerini sifirliyoruz
    pc=0   # Program Sayaci (0. adresten baslar)
    acc = 0  # Akumulator (baslangicta 0'dir)

    print("\nSimulasyon Basliyor")

    # Bellekteki komutlar bitene veya HALT gelene kadar makine dongusunu calistiriyoruz
    while pc < len(komut_listesi):
        # 1. Fetch asamasi: komutu getir, PC'yi artir
        ir, pc = fetch(komut_listesi, pc)

        # 2. Decode asamasi: komutu islem ve sayi olarak ayir
        islem, sayi = decode(ir)

        # Eger komut HALT ise donguyu kirip programi durduruyoruz
        if islem == "HALT":
            print(f"Komut: {ir} -> PC: {pc} | Akumulator: {acc} (Program Durduruldu)")
            break

        # 3. Execute asamasi: islemi yap ve sonucu ACC'ye kaydet
        acc = execute(islem, sayi, acc)

        # Her adim sonunda yazmaclarin guncel durumunu ekrana yazdiriyoruz
        print(f"Komut: {ir} -> PC: {pc} | Akumulator: {acc}")


# Ana fonksiyonu cagirarak programi baslatiyoruz
cpu_calistir()
