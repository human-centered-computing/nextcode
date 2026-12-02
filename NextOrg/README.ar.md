# NextOrg

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)

> تم إعداد هذا المستودع الخاص استنادًا إلى مواصفات إطار العمل. يتطلب التنفيذ والإصدار والجاهزية التشغيلية مراجعة مستقلة. وتُحفظ المواد الأصلية وسجلها في إطار العمل.
>
> [المواصفات المصدرية](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextOrg/README.ar.md) · [التخطيط والتحليل](https://github.com/human-centered-computing/nextroadmap/tree/main/NextOrg)

> **معيار التوطين:** الإنجليزية هي اللغة المرجعية والافتراضية والاحتياطية؛ والألمانية والتركية والعربية ترجمات إلزامية قابلة للاختيار. يجوز الاحتفاظ باللغات الإضافية الموجودة. راجع [سياسة HCC](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

## المستودع واعتماديات الوحدات

- **مستودع المنتج المستقل:** [NextOrg](https://github.com/human-centered-computing/nextorg)
- [دليل مستودعات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.ar.md)

**الوحدات والمستودعات المرتبطة (مراجع تصميمية وليست دليلًا على تكامل عامل):**

- [NextID](https://github.com/human-centered-computing/nextid) · [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.ar.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.ar.md)
- [NextPerson](https://github.com/human-centered-computing/next-person) · [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextPerson/README.ar.md)

## الغرض

NextOrg هو مساحة عمل تطبيق ضمن NextLife مخصصة لـالهياكل التنظيمية والوحدات التنظيمية وعلاقات العضوية.

## معايير التصميم والقبول (مقترحة)

حدّد التسلسل التنظيمي والعضوية ونطاق المسؤولية والتغييرات التاريخية. لا يجوز أن تمنح العضوية التنظيمية وحدها وصولًا غير مقيد.

## الهندسة المعمارية

تندرج هنا الإعدادات والواجهات والتكاملات الخاصة بالتطبيق. يجب أن تبقى مكونات Core المشتركة مفتوحة المصدر ذات إصدارات مستقلة، وأن تتم الإشارة إليها عبر [دليل Core المركزي](https://github.com/human-centered-computing/nextlife-framework/blob/main/Core/README.md) بدلًا من نسخها إلى هذه الوحدة.

## العمل الحالي

يحتوي مستودع NextLife الشخصي على [مساحة عمل تطبيق NextOrg القائمة](https://github.com/muratdelen/NextLife/tree/main/apps/NextOrg). وهي مرجع للتقييم والترحيل لاحقًا؛ **لم يُنسخ كودها المصدري أو إعداداتها إلى هنا بعد**. راجع التبعيات والتراخيص والخصوصية والأسرار قبل أي ترحيل.

**الحالة:** هيكل توثيقي فقط؛ لا يحتوي هذا المستودع بعد على تنفيذ التطبيق المُرحّل.

## واجهة المؤسسات المنفذة للتطوير

تُحفظ المؤسسات والوحدات في PostgreSQL وترتبط كل وحدة بمعرّف مؤسستها UUID. تأتي بيانات البداية من NextConfig بالمخطط 2، مع حفظ التعديلات اليدوية وعلامات الحذف. تعطيل الوحدة العليا يخفي أهدافها التابعة من قائمة التوجيه. واجهة الإدارة والعضويات لم تكتمل بعد، ولم تُنشر هذه النسخة في Docker المحلي.

تتطلب رموز NextID الموقعة الجمهور `nextorg-api` ونطاق المؤسسة (`institution_id` أو `institution_ids`) وصلاحية مستقلة لكل عملية: `nextorg.view` و`nextorg.create` و`nextorg.update` و`nextorg.deactivate` و`nextorg.delete`. الصلاحية `nextorg.global` توسع النطاق فقط ولا تمنح عملية. تُسند الصلاحيات عبر NextRole وNextID ولا يحصل عليها المستخدم تلقائياً.

الحذف النهائي يتطلب تعطيل السجل وعدم وجود وحدات تابعة. يمنع فحص النسخة تحديث بيانات قديمة وتُسجَّل هوية المنفذ والعملية والوقت. للتشغيل انسخ `.env.example` إلى `.env` وأدخل القيم الخاصة ومسار NextConfig ثم نفّذ `docker compose --env-file .env up -d --build`. تُفتح الواجهة المحلية فقط على المنفذ 8199. يجب أن يكون عنوان مفاتيح NextID موثوقاً وقابلاً للوصول من الحاوية؛ لا تعطل التحقق من التوقيع. الاختبارات: `mvn -f backend/pom.xml verify`. هذا تشغيل لواجهة التطوير وليس إصدار إدارة مكتملًا للإنتاج.

## Scoped routing reader

The active routing endpoint requires `nextorg.routing.read`, institution scope and NextOrg audience. It grants no administration. 19 tests pass.
