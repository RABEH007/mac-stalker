# Mac Stalker

**فاحص شبكة محلية وعناوين MAC، بواجهة ويب عربية تعمل على Termux دون إنترنت.**

اكتشف الأجهزة المتصلة بشبكتك، واقرأ عناوين MAC، واعرف الشركة المصنعة لكل جهاز. الفحص كله يجري داخل جهازك، ولا تُرسل أي بيانات إلى الخارج.

![لقطة من واجهة Mac Stalker](docs/screenshot.png)

صفحة المشروع: <https://rabeh007.github.io/mac-stalker/>

---

## المزايا

- **فحص الشبكة المحلية**: يرسل `ping` إلى كل عنوان في النطاق، ثم يقرأ جدول الجيران (ARP) للحصول على عناوين MAC وحالة كل جهاز.
- **قاعدة OUI مدمجة**: أكثر من 40,000 شركة مصنعة من سجل IEEE، دون أي طلب إنترنت أثناء الاستخدام.
- **تمييز العناوين العشوائية**: عناوين MAC المحلية/العشوائية (الشائعة في الهواتف) تُعلَّم بوضوح بدلًا من إظهارها كشركات خاطئة.
- **واجهة ويب محلية**: تعمل على `127.0.0.1` فقط، ومهيأة للهاتف: بطاقات بدل الجدول على الشاشات الصغيرة.
- **تصدير CSV**: حفظ النتائج لاستخدامها في Excel أو أي أداة أخرى.
- **بدون مكتبات Python خارجية**: يعتمد على المكتبة القياسية فقط، وعلى `iproute2` و`ping` المتوفرين في Termux.
- **شفافية**: يمكنك قراءة كل سطر؛ لا تتبّع، ولا تحليلات، ولا اتصالات خارجية.

## التثبيت على Termux

```bash
pkg update
pkg install python iproute2 -y
git clone https://github.com/RABEH007/mac-stalker.git
cd mac-stalker
```

أو استخدم سكربت التثبيت:

```bash
bash install.sh
```

> **اختياري:** لقراءة معلومات Wi‑Fi من Termux:API (عندما لا يتوفر أمر `ip`):
> ```bash
> pkg install termux-api
> ```
> مع تثبيت تطبيق **Termux:API** من F-Droid أو Google Play.

## التشغيل

```bash
python mac_stalker.py
```

سيُفتح المتصفح تلقائيًا على `http://127.0.0.1:8765/`، ثم اضغط **ابدأ الفحص**. إن لم يُفتح المتصفح، افتح الرابط يدويًا.

### الخيارات

| الخيار | الافتراضي | الوصف |
|---|---|---|
| `--host` | `127.0.0.1` | العنوان الذي يستمع عليه الخادم. اجعله `0.0.0.0` فقط إذا أردت فتح الواجهة لأجهزة أخرى على شبكتك. |
| `--port` | `8765` | منفذ الواجهة. |
| `--no-open` | — | لا تفتح المتصفح تلقائيًا. |
| `--version` | — | عرض الإصدار. |

مثال:

```bash
python mac_stalker.py --port 8899 --no-open
```

## كيف تعمل الأداة؟

1. **تحديد الشبكة**: يقرأ `ip addr` و`ip route` لمعرفة الواجهة النشطة والعنوان والبوابة، أو يستخدم `termux-wifi-connectioninfo` كبديل.
2. **مسح ping**: يرسل `ping -c 1` إلى كل عنوان في النطاق (حتى 1024 عنوانًا في المرة) باستخدام 64 عاملًا متوازيًا.
3. **جدول الجيران**: يقرأ `ip neigh show`، وإن لم يتوفر يقرأ `/proc/net/arp`. هذا هو مصدر عناوين MAC.
4. **قاعدة OUI**: يطابق أول 24 بت من عنوان MAC مع قاعدة IEEE المدمجة لاستخراج اسم الشركة.
5. **النتيجة**: تُعرض الأجهزة التي استجابت للفحص، والأجهزة الموجودة في جدول ARP، وهذا الجهاز نفسه.

## ملاحظات أندرويد المهمة

- **جدول ARP قد يكون مخفيًا**: أندرويد يمنع التطبيقات أحيانًا من قراءة جدول الجيران. في هذه الحالة ستعرض الأداة الأجهزة التي استجابت لـ ping فقط، دون عناوين MAC، مع تنبيه واضح.
- **عزل العملاء (AP Isolation)**: بعض شبكات Wi‑Fi العامة تعزل الأجهزة عن بعضها، فلا تظهر الأجهزة الأخرى حتى لو كان الاتصال سليمًا. يمكن تعطيله من إعدادات الراوتر إن كانت الشبكة شبكتك.
- **العناوين العشوائية**: الهواتف الحديثة تستخدم عناوين MAC عشوائية لكل شبكة؛ ستظهر هذه الأجهزة بوسم «خاص (MAC عشوائي)».
- **ping**: تستخدم الأداة `ping` من Termux أو `/system/bin/ping` من أندرويد. إن لم يتوفر أي منهما، تكتفي بجدول ARP وتظهر تنبيهًا بذلك.
- **بدون صلاحيات root**: الأداة لا تحتاج root، لكن بعض الشبكات قد تتطلب صلاحيات أعلى لقراءة جدول ARP. لا تستخدم root إلا إذا كنت تفهم المخاطر.

## تحديث قاعدة OUI

قاعدة الشركات مأخوذة من سجل IEEE الرسمي. لتحديثها:

```bash
python tools/update_oui.py
```

سيُنزّل ملف IEEE ويُعيد بناء `data/oui.csv` (إدخالات MA-L فقط، بصيغة مختصرة).

## الاختبارات

```bash
python -m unittest discover -s tests -v
```

تغطي الاختبارات تطبيع عناوين MAC، وقراءة قاعدة OUI، وتحليل مخرجات `ip neigh` و`/proc/net/arp`، وحساب عناوين الشبكة.

## الاستخدام المسؤول

استخدم الأداة فقط على شبكة تملكها أو لديك إذن صريح بفحصها. فحص شبكات الآخرين قد يخالف القانون أو شروط الخدمة. الأداة لا تجمع أي بيانات ولا ترسلها إلى أي خادم.

## بنية المشروع

```
mac-stalker/
├── mac_stalker.py        # نقطة التشغيل
├── stalker/
│   ├── scanner.py        # تحديد الشبكة، ping، جدول الجيران
│   ├── oui.py            # تحميل قاعدة OUI والبحث فيها
│   └── server.py         # خادم الويب المحلي وواجهة JSON
├── web/index.html        # واجهة المستخدم (عربية، RTL)
├── data/oui.csv          # قاعدة IEEE OUI المدمجة
├── tools/update_oui.py   # تحديث قاعدة OUI
├── tests/test_core.py    # اختبارات الوحدة
├── docs/screenshot.png
├── install.sh
└── LICENSE
```

## الترخيص

[MIT](LICENSE) © 2026 RABEH007

---

## English summary

**Mac Stalker** is a local network and MAC address scanner for Termux with an Arabic, mobile-friendly web UI. It combines a concurrent ping sweep with the kernel neighbor table and a bundled IEEE OUI database to list devices, MAC addresses, and vendors. It uses only the Python standard library, sends no data anywhere, and needs no root by default.

```bash
pkg install python iproute2 -y
python mac_stalker.py
# open http://127.0.0.1:8765/
```

On Android the ARP table may be hidden from unprivileged apps; in that case the scan still lists hosts that answered the ping sweep and shows a clear warning.
