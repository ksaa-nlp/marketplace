# سوق إضافات ksaa-nlp

سوق إضافات (Plugin Marketplace) لـ Claude Code خاص بفريق ksaa-nlp. يجمع في مكان واحد المهارات والأوامر والعملاء وخوادم MCP التي يحتاجها الفريق في مشاريع حوسبة اللغة العربية، فيثبّتها كل عضو بأمر واحد ويحصل على التحديثات تلقائيًا، بدل نسخها يدويًا بين المستودعات.

## التثبيت

من داخل Claude Code:

```
/plugin marketplace add ksaa-nlp/marketplace
/plugin install <اسم-الإضافة>@ksaa-nlp
```

للتجربة محليًا قبل رفع المستودع:

```
/plugin marketplace add ~/dev/ksaa-nlp/marketplace
```

ولتفعيله لكل من يعمل في مستودع معيّن، أضف إلى `.claude/settings.json` في ذلك المستودع:

```json
{
  "extraKnownMarketplaces": {
    "ksaa-nlp": { "source": { "source": "github", "repo": "ksaa-nlp/marketplace" } }
  }
}
```

## الإضافات

| الإضافة | الوصف | الاستدعاء |
|---|---|---|
| [`dga-design`](plugins/dga-design/) | مطابقة تصميم المشروع لكود المنصات، نظام التصميم الوطني الموحد من هيئة الحكومة الرقمية: تدقيق آلي، ثم خطة، ثم تطبيق، ثم تقرير بأرقام بنود قائمة التحقق الرسمية | `/dga-design:dga-design [audit\|apply] [نطاق]` |
| [`feature-test-report`](plugins/feature-test-report/) | سيناريوهات اختبار لميزة من مواصفتها: استخراج المتطلبات، ثم ربط كل سيناريو بدليله، ثم تشغيل ما يمكن تشغيله، ثم تقرير بحكم عن الجاهزية للإصدار. تعمل في أي مشروع | `/feature-test-report:feature-test-report [مسار المواصفة]` |
| [`nca-secure-dev`](plugins/nca-secure-dev/) | تطبيق متطلبات الهيئة الوطنية للأمن السيبراني وتدقيقها: وضع يطبّق الضوابط أثناء كتابة الكود، ووضع يفحص مشروعًا قائمًا بلا تعديل، ثم تقرير التزام عربي لكل ضابط حالته ودليله ومسار معالجته | `/nca-secure-dev:nca-secure-dev [audit\|build\|fix]` |
| [`accessibility-toolbar`](plugins/accessibility-toolbar/) | شريط تفضيلات إتاحة عربي مع مرجع React 5.0.1-rc.1 وZIP للمرشح وتوثيق للتكييف وحدوده، دون ادعاء مطابقة WCAG كاملة | `/accessibility-toolbar:accessibility-toolbar` |
| [`skill-overhead`](plugins/skill-overhead/) | قياس ما تضيفه كل مهارة مثبّتة لـ Claude وCodex وAntigravity إلى نافذة السياق: الوصف المحمّل في كل دور مقابل المتن المحمّل عند الاستدعاء والملفات المرفقة، في جدول عربي مرتب من الأثقل | `/skill-overhead:skill-overhead [--tools ...] [مجلدات إضافية]` |
| [`project-brief`](plugins/project-brief/) | شرح المشروع للناس في Markdown يملكه المشروع: إعداد آمن للتكرار، وتحديث بعد التغييرات المؤثرة، وفحص لتقادم النص والأدلة والترجمات، وتصدير مادة ملخص أو عرض أو تقرير لجمهور ولغة ووجهة نظر يحددها المشروع. أداتها تعمل دون Claude | `/project-brief:project-brief [setup\|update\|check\|export] [خيارات]` |
| [`ksaa-jisr`](plugins/ksaa-jisr/) | «جسر المجمع»: يربط Claude بمنصات المجمع (معجم الرياض، فلك، المستشار اللغوي، «اختصار»، المكتبة الرقمية، الألعاب، بلسم، المرصد) عبر MCP، فيجيب عن أسئلة العربية من المصدر بنصه. يستدعيه Claude تلقائيًا. | `/ksaa-jisr:setup` ثم `/ksaa-jisr:arabic-word [كلمة]` |

## إضافة إضافة جديدة

أنشئ مجلدًا في `plugins/<اسم-الإضافة>/` (الاسم بالإنجليزية، kebab-case).

ضع فيه `.claude-plugin/plugin.json` بالاسم والوصف (بالعربية) والإصدار.

أضف مكوّناتها في مجلداتها المعتادة: `skills/<name>/SKILL.md`، `commands/`، `agents/`، `hooks/hooks.json`، `.mcp.json`.

سجّلها في مصفوفة `plugins` في `.claude-plugin/marketplace.json`:

```json
{ "name": "<اسم-الإضافة>", "source": "./plugins/<اسم-الإضافة>", "description": "وصف عربي موجز" }
```

حدّث جدول الإضافات أعلاه، وشغّل `claude plugin validate .` قبل الالتزام.
