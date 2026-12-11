# NextCode · Yerel çalışma ve GitHub’a gönderim

[English](WORKFLOW.md) · [Türkçe](WORKFLOW.tr.md) · [Modül ana sayfası](../README.tr.md)

Yerel Git/Forgejo pilotu, commit edilmiş iş dalını GitHub’a gitmeden saklayabilir. Yerel kayıt, GitHub’a gönderim, PR’ın birleşmesi ve sürüm yayını birbirinden ayrı durumlardır.

![İş akışının aşamaları ve durma koşulu](../assets/workflow.tr.svg)

## Algoritma

1. **Uygulama dalında commit oluştur.** Uygulamayı ve iş dalını seç. Yalnızca amaçlanan dosyaları inceleyip commit’e ekle.
2. **Yerel NextCode’a kaydet.** Seçili dalı yetkili yerel depoya kaydet; tam commit kimliğini yaz. Yerel kayıt GitHub’a bağlanmaz.
3. **GitHub ile karşılaştır.** Yetkili uzak depodan bilgi çek. Commit soyuna göre eşit, yeni, yerel ileride, GitHub ileride, ayrışmış veya erişilemiyor durumunu göster.
4. **Değişiklik önerisini gönder.** Yalnız açıkça seçilen iş dalını gönder. Kanıtlarıyla PR hazırla; zorla gönderim yapma veya ana dalı doğrudan değiştirme.
5. **İncele ve sonucu kaydet.** Birleştirmeye yetkili kişi ya da uygulama karar verir. İncelenen commit, PR, birleşme ve sürüm durumunu ayrı göster.

## Durma koşulları

Ayrışan dallar açık bir uzlaştırma ve yeniden karşılaştırma ister. Bağlantı hatası `GitHub erişilemiyor` demektir; dalın yokluğunun kanıtı değildir. Yetki, amaç, kaynak sürümü veya kapsam doğrulanamazsa gönderme.

## Kabul ölçütleri (önerilen sınamalar)

- GitHub erişilemezken kurgusal bir dalı kaydet: yerel dal ilerlesin, dışarıya gönderim olmasın.
- Ayrışmış iki dalı karşılaştır: zorla gönderim veya otomatik birleşme oluşmasın.
- İzinli bir iş dalını gönder ve yayımlandı demeden önce uzak SHA’yı doğrula. PR veya sürüm yayını yapıldığını varsayma.

Bu belgeleme değişikliğinde çalıştırma veya canlıya alma yapılmadı.

## Kaynak ve kapsam

- İncelenen `main` commit’i: `f2656585584705ba7c997786e2cd3499cc513353`.
- [Operations](OPERATIONS.md)
- [Deployment](DEPLOYMENT.md)
- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper)
