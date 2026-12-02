# NextLedger — Blockchain & Record Integrity

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)


## Yerel uygulama pilotu — 2026-12-02

Gerçek NextLedger ABCI çekirdeği dört ayrı CometBFT düğümüne bağlandı. Her düğüm kendi API'sini,
kalıcı imzalı işlem kuyruğunu ve durum arayüzünü kullanır. İngilizce varsayılandır; Türkçe,
Almanca ve Arapça (RTL) seçilebilir. Aynı uygulama bağımsız ve NextLife içinde açılır.
[Analiz](docs/LOCAL-PILOT-ANALYSIS.md) ve [kurulum / gerçek testler](docs/LOCAL-DEPLOYMENT.md)
İngilizce kanonik kaynaktır. Bu tek bilgisayarlı sentetik pilottur; bağımsız kriptografik makbuz
kanıtı doğrulaması henüz tamamlanmadı. Gerçek kurum veya kaynak kayıt bağlantısı yapılmadı.

## Purpose

NextLedger, NextLife'ın bağımsız ve ortak veri bütünlüğü ve izinli blok zinciri kanıt modülüdür. Yetkilendirilmiş kayıt sürümlerine kriptografik taahhütler bağlayarak bağımsız yönetilen doğrulama alanlarında değişiklik, kayıt zincirinin kesilmesi ve yetkisiz değiştirmeyi tespit etmeyi amaçlar. Kripto para üretmez ve asıl verinin sahibi değildir.

## Record Lifecycle

`Record revision → cryptographic commitment → digital signature → append-only evidence → independent verification`

## Scope

- Sürümlü kayıt taahhütleri, imzalı kanıt zarfları, yalnız ekleme yapılabilen makbuzlar ve kriptografik doğrulama kanıtları oluşturur.
- Yetkili düzeltme, geri çekme veya geçersiz kılma işlemleri önceki kanıta bağlı yeni sürümle tutulur; eski kanıt gizlice üzerine yazılmaz.
- Belgeler ve yapılandırılmış kayıtlar zincir dışında yetkili kaynak modülü, NextData veya NextStorage'da kalır; şifreleme ve saklama politikası uygulanır. Ham kişisel veri, kimlik bilgisi, oy veya ilişkilendirilebilir kişi kimliği zincire yazılmaz. Hash ve üstveri de bağlantı kurmaya izin verebilir; rastgeleleştirilmiş taahhütler ve onaylı asgari üstveri kullanılır.
- Bağımsız doğrulama esastır; tek yönetici bağımsız güven sağlamaz. Sentetik pilot için [sabit Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core) CometBFT v0.40.0 seçildi. Fabric önceki alternatif olarak korunur.
- Bekleyen kayıt, geçerli kesinleşmiş makbuz, geçersiz/çakışan kayıt ve doğrulamanın geçici olarak kullanılamaması ayırt edilir. Kanıt kayıt bütünlüğünü gösterir; ilk verinin gerçekliğini, hukuka uygunluğunu, insan onayını veya insan faydasını tek başına kanıtlamaz.

## Network Topology

Dört eşit doğrulayıcı adayı: Harran Üniversitesi (yalnız koordinasyon), Hacettepe Üniversitesi, Şanlıurfa Büyükşehir Belediyesi ve Almanya Üniversitesi (geçici etiket). Üç oyla blok kesinleşir; önerici otomatik değişir. İki kurum kaldığında yeni kesinleşme durur. Kalıcı bekleyen işlem alımı ileride ürün katmanında geliştirilecektir; örnek uygulamada yoktur. Dönen düğümler eşitlenir. Kurum katılımı kesinleşmemiştir.

[English specification](docs/NETWORK-TOPOLOGY.md) · [Turkish](docs/NETWORK-TOPOLOGY.tr.md)

## Module Boundaries

NextLedger kriptografik taahhüt, makbuz, doğrulama kanıtı ve yalnız eklemeli sürüm bağlantılarının sahibidir; asıl kayıt, kimlik, yetki kararı veya bağımsız denetim sonucu onun sahipliğinde değildir. NextID/NextRole kimlik/yetkiyi, NextApproval insan kararını, NextAudit bağımsız doğrulamayı, NextLog kısıtlı teknik kayıtları, NextMonitor sağlığı, NextConfig özel kurumsal ayar ve güvenli anahtar referanslarını yönetir. NextCollect, NextContribution, NextResult ve NextApproval uygun kanıt sunabilir. NextVote oy gizliliğini korur; seçmenle ilişkilendirilmiş oylar yerine yalnız onaylı toplu veya ilişkilendirilemez kanıtlar kullanılır.

## References

- [Architecture & evidence contract (English)](docs/ARCHITECTURE.md)
- [Synthetic pilot acceptance plan (English)](docs/SYNTHETIC-PILOT.md)
- [NextLedger](https://github.com/human-centered-computing/nextledger)
- [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.tr.md)
- [NextRoadmap analizi](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [CometBFT Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [Implementation roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)
- [Synthetic Docker testnet](deploy/testnet/README.md)
- [Historical Fabric alternative](https://hyperledger-fabric.readthedocs.io/en/latest/)
- [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final)
- [RFC 9162](https://datatracker.ietf.org/doc/html/rfc9162)

**Durum:** Çalışan yerel sentetik uygulama pilotu. Tarihli kabul kaydı yukarıdadır; üretime hazır olma ve kurumsal kurulum henüz doğrulanmadı.
