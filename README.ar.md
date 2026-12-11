[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextCode

![شخصان يقارنان رسومات التعديلات المحلية بالدفاتر المنشورة.](assets/module-cover.jpg)

[سير العمل والخوارزمية (بالإنجليزية)](docs/WORKFLOW.md)

> تم إعداد هذا المستودع الخاص استنادًا إلى مواصفات إطار العمل. يتطلب التنفيذ والإصدار والجاهزية التشغيلية مراجعة مستقلة. وتُحفظ المواد الأصلية وسجلها في إطار العمل.
>
> [المواصفات المصدرية](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextCode/README.ar.md) · [التخطيط والتحليل](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCode)

> **معيار التوطين:** الإنجليزية هي اللغة المرجعية والافتراضية والاحتياطية؛ والألمانية والتركية والعربية ترجمات إلزامية قابلة للاختيار. يجوز الاحتفاظ باللغات الإضافية الموجودة. راجع [سياسة HCC](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

NextCode هو مكوّن NextLife المقترح والمستقل عن المزود لإدارة الكود المصدري والإصدارات. GitHub هو النظام الخلفي التشغيلي الأول؛ والبنية التحتية المحلية خيار للاستمرارية والتكامل المستقبلي، لا مجرد وجهة اختيارية للنشر.

## المستودع واعتماديات الوحدات

- **مستودع المنتج المستقل:** [NextCode](https://github.com/human-centered-computing/nextcode)
- [دليل مستودعات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.ar.md)

**الوحدات والمستودعات المرتبطة (مراجع تصميمية وليست دليلًا على تكامل عامل):**

- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) · [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextDeveloper/README.ar.md)
- [NextID](https://github.com/human-centered-computing/nextid) · [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.ar.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.ar.md)

## النطاق

- مستودعات مستقلة للمنتجات وسجل Git والفروع والوسوم وطلبات الدمج وأدلة المراجعة والبيانات الوصفية للإصدارات.
- استخدام مستودعات GitHub وطلبات الدمج ضمن Human-Centered Computing مبدئيًا. الحفاظ على رؤية المشاريع وضوابط الوصول؛ لا تصبح عامة إلا الإصدارات المعتمدة.
- تحديد معرفات مستقرة للمستودعات والمراجعات وعقود المحولات وأحداث المساهمة لـ NextDeveloper وNextContribution.
- تقييم Forgejo أو GitLab المستضاف ذاتيًا للتشغيل المحلي المصرح به؛ لم يُختر أي منهما كخيار إلزامي. إبقاء GitHub متكاملًا عند جاهزية خدمات NextCode المحلية.
- نسخ سجل Git وLFS بصورة آمنة؛ وتصدير القضايا والمراجعات والبيانات الوصفية للمشاريع والمرفقات بشكل منفصل. اختبار الاستعادة والتكامل المستمر المستقل وذاكرات التبعيات المؤقتة، والتوفيق بين التحديثات المتباينة بحل صريح للتعارض بدل الكتابة العمياء.

## مراحل التسليم

1. سير عمل يبدأ بـ GitHub وعقود مستقلة عن المزود.
2. تجربة للنسخ الاحتياطي والاستعادة محليًا؛ البناء والاختبار دون اتصال وإعادة المزامنة المنضبطة.
3. تطوير خدمات NextCode المستقلة ودمج GitHub والنظام الخلفي المحلي المتحقق منه.

**الحالة:** توثيق وتخطيط فقط؛ لا يُدّعى وجود خدمة NextCode أو منصة استضافة كود محلية مثبتة. راجع [هندسة المصنع](https://github.com/human-centered-computing/nextlife-framework/blob/main/docs/software-factory-architecture.md).

## النموذج المحلي المنفذ: مركز شيفرة التطبيقات

يتضمن NextCode الآن مجلدات بأسماء التطبيقات وأدوات لاستيراد نسخ commit متحقق منها وخادم Git خاص باستخدام Forgejo داخل Docker. يعمل Git المحلي دون GitHub؛ وتحافظ المزامنة الصريحة على السجلات المتباينة. تم الحفاظ على المستودعات والمحتوى الأصلي. يحل هذا القرار محل تنظيم الشيفرة السابق في مستودعات مستقلة. [التشغيل والأوامر والحدود](docs/OPERATIONS.md) و[حالة الاستيراد](docs/import-status.json). لم يتم بعد التحقق من النشر على الخادم أو دخول NextID الموحد أو عمل المصنع بالكامل دون اتصال. دليل التشغيل التفصيلي باللغة الإنجليزية.

## تحديث الوصول عبر NextLife

تم ربط قائمة NextLife المحلية بتسجيل الدخول الموحد عبر NextID. تم التحقق في المتصفح من صلاحيات `muratdelen` الإدارية ولوحة إدارة NextCode. يظل هذا تثبيتاً محلياً. تسجل مصادر الأطراف الخارجية في [NextOpenSource/Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core) وتبقى تعديلات التطبيقات داخل NextCode. [دليل التشغيل](docs/OPERATIONS.md).

## Deployment

[Deployment overview](docs/DEPLOYMENT.ar.md)
