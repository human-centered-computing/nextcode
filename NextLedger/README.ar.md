# NextLedger — Blockchain & Record Integrity

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)


## تجربة التطبيق المحلية — 2026-12-02

أصبح تطبيق NextLedger ABCI الحقيقي متصلاً بأربع عقد CometBFT منفصلة. لكل عقدة واجهة API
وطابور دائم للمعاملات الموقعة وصفحة حالة. الإنجليزية افتراضية مع التركية والألمانية والعربية RTL.
يعمل التطبيق نفسه مستقلاً وداخل NextLife. [التحليل](docs/LOCAL-PILOT-ANALYSIS.md)
و[التثبيت والاختبارات](docs/LOCAL-DEPLOYMENT.md) مرجعان معتمدان بالإنجليزية.
هذه تجربة اصطناعية على جهاز واحد؛ التحقق المستقل من أدلة الإيصالات لم يكتمل بعد.
لم يتم ربط مؤسسات فعلية أو سجلات مصدر حقيقية.

## Purpose

NextLedger وحدة مستقلة ومشتركة لإثبات سلامة السجلات عبر سلسلة كتل ذات أذونات ضمن NextLife. تربط الالتزامات التشفيرية بإصدارات السجلات المصرح بها بهدف كشف التلاعب والاقتطاع والاستبدال غير المصرح به في مجالات تحقق تديرها جهات مستقلة. لا تصدر عملة ولا تملك البيانات المصدرية.

## Record Lifecycle

`Record revision → cryptographic commitment → digital signature → append-only evidence → independent verification`

## Scope

- إنشاء التزامات مشفرة ذات إصدارات وأغلفة أدلة موقعة وإيصالات قابلة للإلحاق فقط وأدلة تشفيرية قابلة للتحقق.
- تسجيل التصحيحات أو السحب أو الاستبدال المصرح بها كإصدار جديد مرتبط؛ وعدم الكتابة فوق الأدلة السابقة خفية.
- إبقاء المستندات والسجلات المنظمة خارج السلسلة في الوحدة المصدرية أو NextData أو NextStorage مع تشفير وسياسة احتفاظ. عدم وضع بيانات شخصية خام أو بيانات اعتماد أو أصوات أو معرفات أشخاص قابلة للربط على السلسلة. قد تكشف التجزئات والبيانات الوصفية المعلومات أيضًا؛ تستخدم التزامات عشوائية وبيانات وصفية دنيا معتمدة.
- التحقق المستقل والحوكمة متعددة المؤسسات؛ المسؤول الواحد لا يمثل مجالات ثقة مستقلة. تم اختيار CometBFT v0.40.0 للتجربة الاصطناعية، ويظل Fabric بديلاً تاريخياً.
- التمييز بين الدليل المعلق والإيصال الصحيح المؤكد والتعارض أو عدم الصلاحية وتعذر التحقق. إثبات السلامة لا يثبت حقيقة السجل أو مشروعيته أو الموافقة البشرية أو المنفعة البشرية.

## Network Topology

أربعة مدققين متساويي الوزن مرشحون: جامعة حران (التنسيق فقط)، جامعة حاجت تبه، بلدية شانلي أورفا الكبرى، وAlmanya Üniversitesi (اسم مؤقت). يلزم ثلاثة أصوات لتأكيد الكتلة ويتبدل المقترح تلقائياً. مع عقدتين نشطتين يتوقف التأكيد الجديد. قائمة الانتظار الدائمة وظيفة منتج مخططة، وتزامن العقد عند العودة. لا توجد مشاركة مؤسسية مؤكدة.

[English specification](docs/NETWORK-TOPOLOGY.md) · [Turkish](docs/NETWORK-TOPOLOGY.tr.md)

## Module Boundaries

تملك NextLedger الالتزامات التشفيرية والإيصالات وأدلة التحقق ومراجع الإصدارات القابلة للإلحاق فقط، لا السجلات المصدرية أو الهوية أو قرارات التفويض أو نتائج التدقيق المستقل. يدير NextID/NextRole الهوية والصلاحيات، وNextApproval القرارات البشرية، وNextAudit التحقق المستقل، وNextLog الأحداث التشغيلية المقيدة، وNextMonitor حالة الخدمات، وNextConfig الإعدادات الخاصة ومراجع المفاتيح الآمنة. يمكن لوحدات NextCollect وNextContribution وNextResult وNextApproval إرسال الأدلة المناسبة. يحافظ NextVote على سرية الاقتراع باستخدام أدلة مجمعة معتمدة أو غير قابلة للربط فقط.

## References

- [Architecture & evidence contract (English)](docs/ARCHITECTURE.md)
- [Synthetic pilot acceptance plan (English)](docs/SYNTHETIC-PILOT.md)
- [NextLedger](https://github.com/human-centered-computing/nextledger)
- [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.ar.md)
- [تحليل NextRoadmap](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [CometBFT Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [Implementation roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)
- [Synthetic Docker testnet](deploy/testnet/README.md)
- [Historical Fabric alternative](https://hyperledger-fabric.readthedocs.io/en/latest/)
- [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final)
- [RFC 9162](https://datatracker.ietf.org/doc/html/rfc9162)

**الحالة:** تطبيق محلي تجريبي يعمل ببيانات اصطناعية. راجع سجل القبول أعلاه؛ لم تثبت الجاهزية للإنتاج أو النشر المؤسسي.
