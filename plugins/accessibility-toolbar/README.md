# شريط تفضيلات الإتاحة للمواقع العربية

إضافة `accessibility-toolbar` لسوق `ksaa-nlp`، إصدار الإضافة **0.2.0**، مع مرجع React **5.0.1-rc.1** (مرشح مراجعة). مبنية على المصدر [arabic-accessibility-toolbar](https://github.com/haithamnaddaf/arabic-accessibility-toolbar) بترخيص MIT وحفظ نسبة المؤلف.

## المحتوى

- `skills/accessibility-toolbar/SKILL.md`: تعليمات المهارة بالعربية.
- `skills/accessibility-toolbar/assets/`: مكوّن React/CSS واختبارات المرجع.
- `skills/accessibility-toolbar/references/`: مرجع التكييف وأفضل الممارسات و[نتائج المرشح وحدوده](skills/accessibility-toolbar/references/validation-rc1.md).
- [تنزيل مرشح 5.0.1-rc.1](downloads/accessibility-toolbar-5.0.1-rc.1.zip)؛ [نسخة V5.0.0 السابقة](downloads/accessibility-toolbar-v5.zip) محفوظة دون تعديل.
- `downloads/manifest.json` و`downloads/SHA256SUMS`: بيانات النسختين والبصمات.

## الاستخدام والحدود

اقرأ `SKILL.md` ومرجع `framework-adaptation.md` قبل الدمج. المرجع المرفق React مع Tailwind؛ Vue وAngular وJavaScript وغيرها إرشادات تكييف مستقلة. الشريط لا يجعل الموقع مطابقًا لـWCAG أو ADA، ولا يعالج بنية الموقع غير الميسّرة. وضع ADHD دليل اختياري وليس ادعاءً علاجيًا.

المرشح يعالج حصر التركيز، وخلفية الوضع الداكن، وتموضع المشغّل. نجحت 16/16 حالة وحدة وتفاعل وفحص TypeScript، وتحقق مسار التركيز في Safari مع VoiceOver وFirefox. لم تُتحقق الإعلانات الصوتية لـVoiceOver أو NVDA أو اللمس المادي. لا اعتماد رسمي. لا تشمل حزمة التنزيل وثائق الإيداع الحكومية الداخلية.

## المصدر والترخيص

- المصدر التاريخي: <https://github.com/haithamnaddaf/arabic-accessibility-toolbar>
- الترخيص: [MIT](./LICENSE)
