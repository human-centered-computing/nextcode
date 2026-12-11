[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextCode

![İki kişi yerel değişiklik çizimlerini yayımlanmış kayıt defterleriyle karşılaştırıyor.](assets/module-cover.jpg)

[İş akışı ve algoritma](docs/WORKFLOW.tr.md)

> Bu özel depo Framework tanımından başlatılmıştır. Geliştirme, sürüm ve işletim hazırlığı ayrı inceleme gerektirir. Asıl Framework malzemesi ve geçmişi korunur.
>
> [Kaynak tanım](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextCode/README.tr.md) · [Planlama ve analiz](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCode)

> **Yerelleştirme standardı:** İngilizce esas, varsayılan ve yedek dildir; Almanca, Türkçe ve Arapça zorunlu seçilebilir çevirilerdir. Mevcut ek diller korunabilir. Bkz. [HCC politikası](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

NextCode, NextLife'ın sağlayıcıdan bağımsız kaynak kod ve sürüm yönetimi bileşeni olarak planlanmaktadır. GitHub ilk çalışma altyapısıdır; yerel altyapı yalnızca yayın hedefi değil, iş sürekliliği ve gelecekteki entegrasyon seçeneğidir.

## Depo ve modül bağımlılıkları

- **Bağımsız ürün deposu:** [NextCode](https://github.com/human-centered-computing/nextcode)
- [Framework depo kataloğu](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.tr.md)

**İlgili modüller ve depolar (tasarım bağlantılarıdır; çalışan entegrasyon kanıtı değildir):**

- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) · [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextDeveloper/README.tr.md)
- [NextID](https://github.com/human-centered-computing/nextid) · [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.tr.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.tr.md)

## Kapsam

- Bağımsız ürün depoları, Git geçmişi, dallar, etiketler, pull request, inceleme kanıtları ve sürüm kayıtları.
- İlk aşamada Human-Centered Computing altındaki GitHub Repositories ve Pull Requests kullanılacak. Mevcut gizlilik ve erişim kontrolleri korunacak; yalnızca onaylanan yayınlar açık olacak.
- NextDeveloper ve NextContribution için kalıcı depo/sürüm kimlikleri, adaptör sözleşmeleri ve katkı olayları tanımlanacak.
- Yetkili yerel altyapı için Forgejo veya self-managed GitLab pilotla değerlendirilecek. Hiçbiri zorunlu bağımlılık değildir. NextCode kendi servislerini geliştirdiğinde GitHub entegrasyonu korunacak.
- Git geçmişi ve LFS güvenli şekilde aynalanacak; görevler, incelemeler, proje kayıtları ve ekler ayrıca dışa aktarılacak. Geri yükleme, bağımsız CI ve bağımlılık önbelleği test edilecek; çakışmalar kontrolsüz üzerine yazmayla değil, denetlenerek çözülecek.

## Geliştirme sırası

1. GitHub öncelikli iş akışları ve sağlayıcıdan bağımsız sözleşmeler.
2. Yerel yedekleme ve geri yükleme pilotu; çevrim dışı derleme/test ve kontrollü senkronizasyon.
3. Bağımsız NextCode servisleri ve GitHub ile doğrulanmış yerel altyapı entegrasyonu.

**Durum:** Planlama ve dokümantasyon. NextCode servisi veya yerel Git sunucusu henüz kurulmuş değildir. Bkz. [fabrika mimarisi](https://github.com/human-centered-computing/nextlife-framework/blob/main/docs/software-factory-architecture.md).

## Uygulanan yerel pilot: merkezi uygulama kodları

NextCode artık uygulama adına göre kod klasörleri, doğrulanan commit aktarım araçları ve Docker içinde özel Forgejo Git sunucusu içerir. GitHub olmadan yerel Git kullanılabilir; açıkça başlatılan eşitleme farklı geçmişleri korur. Eski depolar ve özgün içerik korunmuştur. Bu karar önceki bağımsız ürün deposu kod yerleşiminin yerine geçer. [İşletim, komutlar ve sınırlar](docs/OPERATIONS.md) ve [aktarım durumu](docs/import-status.json). Sunucu kurulumu, NextID SSO ve fabrikanın tamamen çevrimdışı çalışması henüz doğrulanmamıştır. Ayrıntılı işletim belgesi İngilizcedir.

## NextLife erişim güncellemesi

Yerel NextLife menüsü ve NextID otomatik girişi bağlandı. `muratdelen` yönetici erişimi, NextCode yönetim paneli dahil gerçek tarayıcıda doğrulandı. Bu hâlâ yerel kurulumdur. Üçüncü taraf kaynaklar [NextOpenSource/Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core) altında, uygulama uyarlamaları NextCode içinde tutulur. [İşletim belgesi](docs/OPERATIONS.md).

## Deployment

[Kurulum rehberi](docs/DEPLOYMENT.tr.md)
