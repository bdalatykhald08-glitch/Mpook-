# mpook — منصة التعلم الذاتي وتوثيق الحلول البرمجية

<p align="center">
  <strong>منصة عربية بدون تشتيت لتوثيق الاستفسارات المنطقية، مشاركة الحلول البرمجية، المدونات، والمقالات التقنية.</strong>
</p>

---

## نظرة عامة (Overview)

**mpook** هو مشروع ويب متكامل مبني بمعمارية منفصلة (**Decoupled Architecture**) تفصل بين:
1. **الواجهة الخلفية (Backend):** واجهة برمجة تطبيقات (RESTful API) مبنية بـ **Django** و **Django REST Framework** مع مصادقة **JWT** وإدارة الصلاحيات والترشيح والتقسيم (Pagination).
2. **الواجهة الأمامية (Frontend):** واجهة خفيفة وسريعة مبنية بـ **HTML5 / CSS3 / Vanilla JavaScript (ES Modules)** بتصميم متجاوب يدعم اللغة العربية (**RTL**) وهوية بصرية برتقالية (`#ea580c`).

> **حالة المشروع (Portfolio Snapshot / Archive):**
> تم تجميد هذا المشروع كمرجع في معرض الأعمال (Portfolio) بعد إتمام بناء المعمارية والواجهة الأمامية ونشرها على Render (`Mpook--2`)، وذلك للانتقال للتركيز على مشاريع أخرى (نظام إدارة المقررات الجامعية وتدريب Excel / Odoo ERP).

---

## المميزات الأساسية (Key Features)

- **إدارة الاستفسارات والحلول (Queries):** إنشاء وتصفح الاستفسارات المنطقية والبرمجية مع عرض مقسّم (Pagination) ودعم وضع القراءة فقط للزوار.
- **المقالات والمدونات (Blogs & Articles):** قسم مخصص لتصفح المقالات والتدوينات التقنية المركّزة.
- **المصادقة والأمان (Authentication):** نظام تسجيل دخول متكامل باستخدام **JSON Web Tokens (JWT)** عبر `djangorestframework-simplejwt` مع دعم تحديث التوكن (`refresh`).
- **الملف الشخصي (Profile):** عرض وإدارة بيانات المستخدم المسجّل.
- **واجهات مهيأة للإنتاج:** دعم `django-cors-headers` لربط النطاقات المنفصلة، ودعم `django-filter` للبحث والتصفية، بالإضافة إلى تحديد معدلات الطلبات (`Throttling`).
- **تجربة مستخدم عربية (RTL):** تصميم متجاوب للهاتف وسطح المكتب بهوية موحدة وشعار SVG مخصص.

---

## التقنيات المستخدمة (Tech Stack)

### الواجهة الخلفية (Backend)
- **Python 3**
- **Django**
- **Django REST Framework (DRF)**
- **SimpleJWT** (`rest_framework_simplejwt`)
- **django-cors-headers**
- **django-filter**
- **Gunicorn** (للنشر في بيئة الإنتاج)

### الواجهة الأمامية (Frontend)
- **HTML5 & CSS3** (متغيرات CSS، تصميم متجاوب، دعم RTL)
- **Vanilla JavaScript** (ES Modules)

### النشر والأدوات (Deployment & Tools)
- **Render** (Static Site للواجهة الأمامية، Web Service للباك إند)
- **Git & GitHub**
- **REST Client (`api.http`)** لاختبار نقاط النهاية يدوياً داخل VS Code

---

## البنية التنظيمية للمشروع (Project Structure)

```text
mpook/
├── Mpook/                 # التطبيق الرئيسي في Django (models, views, serializers, permissions, urls)
├── pages/                 # تطبيق الصفحات والمسارات الإضافية
├── roadmap/               # إعدادات المشروع (settings.py, urls.py, wsgi.py, asgi.py)
├── mpook_ui/              # الواجهة الأمامية المنفصلة (Static Site)
│   ├── index.html         # الصفحة الرئيسية وعرض الاستفسارات
│   ├── login.html         # صفحة تسجيل الدخول بـ JWT
│   ├── blogs.html         # صفحة المدونة
│   ├── articles.html      # صفحة المقالات
│   ├── profile.html       # صفحة الملف الشخصي
│   ├── style.css          # التنسيقات والهوية البصرية (#ea580c)
│   └── js/                # ملفات JavaScript (ES Modules)
│       ├── config.js      # إعدادات رابط الـ API ومفاتيح التخزين المحلي
│       ├── api.js         # دوال الاتصال بالخادم (fetch wrapper)
│       ├── auth.js        # إدارة تسجيل الدخول وتخزين/تحديث JWT
│       ├── queries.js     # منطق الاستفسارات
│       ├── blogs.js       # منطق المدونة
│       ├── articles.js    # منطق المقالات
│       ├── profile.js     # منطق الملف الشخصي
│       └── ui.js          # تهيئة التخطيط ورسائل الحالة
├── api.http               # ملف اختبارات يدوية لنقاط الـ API
├── manage.py
└── README.md
