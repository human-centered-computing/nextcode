# NextOrg

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)

> Bu özel depo Framework tanımından başlatılmıştır. Geliştirme, sürüm ve işletim hazırlığı ayrı inceleme gerektirir. Asıl Framework malzemesi ve geçmişi korunur.
>
> [Kaynak tanım](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextOrg/README.tr.md) · [Planlama ve analiz](https://github.com/human-centered-computing/nextroadmap/tree/main/NextOrg)

> **Yerelleştirme standardı:** İngilizce esas, varsayılan ve yedek dildir; Almanca, Türkçe ve Arapça zorunlu seçilebilir çevirilerdir. Mevcut ek diller korunabilir. Bkz. [HCC politikası](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

## Depo ve modül bağımlılıkları

- **Bağımsız ürün deposu:** [NextOrg](https://github.com/human-centered-computing/nextorg)
- [Framework depo kataloğu](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.tr.md)

**İlgili modüller ve depolar (tasarım bağlantılarıdır; çalışan entegrasyon kanıtı değildir):**

- [NextID](https://github.com/human-centered-computing/nextid) · [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.tr.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.tr.md)
- [NextPerson](https://github.com/human-centered-computing/next-person) · [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextPerson/README.tr.md)

## Amaç

NextOrg, NextLife platformunda organizasyon yapıları, kurumsal birimler ve üyelik ilişkileri için planlanan uygulama çalışma alanıdır.

## Tasarım ve kabul ölçütleri (önerilen)

Organizasyon hiyerarşisini, üyeliği, sorumluluk kapsamını ve geçmiş değişiklikleri tanımlayın. Organizasyon üyeliği tek başına sınırsız erişim sağlamamalıdır.

## Mimari

Uygulamaya özgü ayarlar, arayüzler ve entegrasyonlar burada bulunur. Ortak açık kaynak Core bileşenlerini buraya kopyalamak yerine [merkezî Core kataloğundan](https://github.com/human-centered-computing/nextlife-framework/blob/main/Core/README.tr.md) sürümleri belirlenerek kullanırız.

## Mevcut çalışma

Kişisel NextLife deposunda [mevcut NextOrg uygulama klasörü](https://github.com/muratdelen/NextLife/tree/main/apps/NextOrg) bulunuyor. Bu bağlantı ileride inceleme ve uyarlama için referanstır; **kaynak kodlar ve yapılandırmalar bu depoya henüz aktarılmadı**. Taşımadan önce bağımlılıklar, lisanslar, gizlilik ve sır niteliğindeki veriler gözden geçirilmelidir.

**Durum:** Yalnızca başlangıç dokümantasyonu; uygulama kodunun aktarımı yapılmadı.

## Kurum API’si: uygulanan geliştirme kapsamı

Kurumlar ve birimler PostgreSQL üzerinde saklanır; her birim kurum UUID’sine bağlıdır. NextConfig şema 2 başlangıç verileri okunur. Elle yapılan değişiklikler ve silme kayıtları korunur. Pasif üst birimin alt birimleri yönlendirme listesinden gizlenir. Yönetim ekranı ve üyelik işlemleri henüz tamamlanmadı; bu sürüm yerel Docker ortamına dağıtılmadı.

NextID imzalı oturumunda `nextorg-api` hedefi, kurum kapsamı (`institution_id` veya `institution_ids`) ve ayrı işlem izni gerekir: `nextorg.view`, `nextorg.create`, `nextorg.update`, `nextorg.deactivate`, `nextorg.delete`. İsteğe bağlı `nextorg.global` yalnızca kurum kapsamını genişletir. Genel yönetici rolü bu izinlerin yerine geçmez. Kullanıcıya otomatik yetki verilmez; atamalar NextRole/NextID üzerinden yapılır.

Pasife alma ve yeniden etkinleştirme ayrı izinle yapılır. Kalıcı silme için kayıt pasif olmalı ve bağlı alt kaydı bulunmamalıdır. Sürüm denetimi eski kayıtla güncellemeyi engeller. İşlemin kimliği, yapan kullanıcı ve zamanı kaydedilir; NextVoice geçmiş hedef bilgilerini korur.

Yerel API: `.env.example` dosyasını `.env` olarak kopyalayın; özel parola, konteynerden erişilebilen güvenilir NextID anahtar adresi ve NextConfig katalog yolunu doldurun. `docker compose --env-file .env up -d --build` komutunu çalıştırın. API yalnızca yerel 8199 portunu açar. Yerel sertifika için güven deposu veya kurum Docker ağındaki dahili anahtar adresi gerekir; imza ve kurum denetimini kapatmayın. Test: `mvn -f backend/pom.xml verify`. Bu komut yönetim arayüzünün tamamlandığı veya üretim yayını yapıldığı anlamına gelmez.

## Scoped routing reader

`GET /api/nextorg/routing-targets?institutionId=<uuid>` yalnız aktif hedef ağacını döndürür. Ayrı `nextorg.routing.read` izni, kurum kapsamı ve doğru hedef belirteci gerekir. Okuyucuya yönetim yetkisi verilmez; geri bildirim gönderenlere NextOrg yönetim izni gerekmez. 19 test geçti.
