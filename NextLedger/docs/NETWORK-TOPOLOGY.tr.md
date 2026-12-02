# Network Topology & Consortium Governance

> **Önceki pilot topolojisi — karar geçmişi:** Aşağıdaki Fabric/HCC tasarımı tarihsel referanstır. Güncel dört doğrulayıcılı CometBFT pilotu için [test ortamı](../deploy/testnet/README.md) ve [yol haritası](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.tr.md). Harran, Hacettepe, Şanlıurfa Büyükşehir Belediyesi ve Almanya Üniversitesi yalnız adaydır. Dörtte üç onay gerekir.

[English — canonical specification](NETWORK-TOPOLOGY.md)

**Status:** Kurucunun belirlediği iki başlangıç organizasyonu Harran Üniversitesi ve Human-Centered Computing (HCC). Bu bir mimari ve sentetik pilot önerisidir; gerçek kurum katılımı, yetkili kişiler, altyapı, sertifika, veri paylaşımı ve işletim için ayrıca kurumsal yetki gerekir.

## Initial Consortium

| Organization | Application MSP | Ordering MSP | Peer | Orderer |
| --- | --- | --- | ---: | ---: |
| Harran University | HarranMSP | HarranOrdererMSP | 1 | 2 |
| Human-Centered Computing | HCCMSP | HCCOrdererMSP | 1 | 2 |
| Total | | | 2 | 4 |

Hyperledger Fabric 3.x SmartBFT destekli, incelenmiş ve sabitlenmiş sürüm pilot adayıdır. Her kurum ayrı yönetim, sertifika otoritesi/güven kökü, MSP, TLS kimliği, anahtar saklama, yedek ve bağımsız kontrol noktası yönetir. Tablodaki kimlikler örnektir. Tek yöneticiyle simülasyon gerçek bağımsızlık göstermez. Canlı kullanımda kurum başına iki peer değerlendirilir.

## Consensus & Fault Model

Dört SmartBFT orderer ile f=1, quorum=3: bir hatalı orderer tolere edilebilir. Bir kurumun iki orderer'ı birlikte kaybedilirse ya da kurum bütünüyle ele geçirilirse kurumsal düzeyde hata toleransı garanti edilmez. İlk endorsement politikası `AND('HarranMSP.peer','HCCMSP.peer')`; iki kurumun teknik doğrulaması da gerekir. Bir peer kaybı da yeni yazmayı durdurabilir. İnsan onayı, teknik endorsement ve ordering consensus ayrı süreçlerdir. İşlem başarıyla doğrulanıp commit edilmeden kesin makbuz üretilmez; quorum veya endorsement kaybında güvenli biçimde beklenir.

## Evidence & Channel Isolation

Başlangıç sentetik ortak kanal: `nextledger-evidence`. Asıl veri, nonce ve eşlemeler zincir dışında; yalnız uygun rastgeleleştirilmiş kriptografik taahhüt, imza ve asgari üstveri zincirde. Düzeltme bağlı yeni sürüm olarak eklenir. Yeni peer yetkili kanalın geçmişini de görebileceğinden katılım öncesi veri ifşası ve erişim değerlendirilir; gerekirse ayrı kanallar kullanılır. Gerçek kişisel veri, ham kayıt, gizli oy ve anahtarlar pilota alınmaz.

## Membership & Expansion

1. Yeni kurumun yetkisi, amacı, güven kökleri, geçmiş veri erişiminin etkisi ve işletim sorumluluğu incelenir.
2. Rol ayrı ayrı belirlenir: yetkili istemci, peer/üye, endorser veya ordering operatörü. Üyelik otomatik olarak tüm rolleri vermez.
3. İlk aşamada iki kurumun yetkili kanal yöneticilerinin, geçerli konfigürasyon politikasına uygun onay ve imzaları gerekir. Ordering üyeliği değişiminde ilgili orderer politikası da uygulanır. NextApproval insan kararını kayıt altına alır.
4. MSP/sertifika ve konfigürasyon yetkili şekilde tanımlanır; peer senkronizasyonu, geçmiş ve kontrol noktaları doğrulanır.
5. Endorsement ve lifecycle politikaları sürümlenerek gözden geçirilir. Orderer değişiklikleri yalnız mevcut consenters sağlıklıyken, desteklenen BFT üyelik prosedürü, senkronizasyon, onay, quorum ve sağlık doğrulamasıyla yapılır.
6. Üyelik, roller, geçerli politika sürümü, iptal/çıkış, bağımsız yönetim ve kurtarma testleri denetlenebilir biçimde kaydedilir.

## Target Growth

| Stage | Ordering Model | Fault Model |
| --- | --- | --- |
| 2 kurum | 2 + 2 = 4 orderer | Bir orderer hatası; bütün kurum kaybına dayanıklılık yok |
| 3. ve sonraki kurumlar | Önce onaylı role göre istemci/peer; mevcut sağlıklı ordering düzeni korunur | Yeni üyelik otomatik ek hata toleransı sağlamaz |
| 4 bağımsız ordering kurumu | 1 + 1 + 1 + 1 = 4 orderer | Varsayımlar altında bir bağımsız kurum/orderer kaybı |
| Daha büyük örnek | 7 orderer, bağımsız hata alanları | f=2, quorum=5; ortak riskler incelenir |

İki üyeyi uygulama koduna kalıcı olarak sabitlemeyiz; üyelik ve yönetim politikaları sürümlü olur. Her kurumun orderer çalıştırması zorunlu değildir. Gerçek veri veya bağlantı için ayrı izin, operasyonel güvenlik, bağımsız anahtar saklama, testler ve kurumsal yönetişim gerekir.

## Module Responsibilities

NextCollect ve yetkili kaynaklar kanıt sunar; NextLedger taahhüt, sürüm zinciri ve makbuzları yönetir; NextConfig özel ayarlar ve güvenli anahtar referanslarını tutar; NextApproval insan onayını kaydeder; NextAudit ve NextSecurity bağımsız inceleme/test; NextMonitor ve NextLog teknik sağlık ve kısıtlı denetim kayıtları sağlar. NextID/NextRole Fabric yöneticiliğini otomatik vermez.

## References

Ayrıntılı kurallar ve resmi Fabric kaynakları için [English specification](NETWORK-TOPOLOGY.md); testler için [Synthetic Pilot & Acceptance](SYNTHETIC-PILOT.md).
