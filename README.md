mpook — منصة التعلم الذاتي وتوثيق الحلول البرمجية
منصة عربية بدون تشتيت لتوثيق الاستفسارات المنطقية، مشاركة الحلول البرمجية، المدونات، والمقالات التقنية.

نظرة عامة (Overview)
mpook هو مشروع ويب متكامل مبني بمعمارية منفصلة (Decoupled Architecture) تفصل بين:

الواجهة الخلفية (Backend): واجهة برمجة تطبيقات (RESTful API) مبنية بـ Django و Django REST Framework مع مصادقة JWT وإدارة الصلاحيات والترشيح والتقسيم (Pagination).
الواجهة الأمامية (Frontend): واجهة خفيفة وسريعة مبنية بـ HTML5 / CSS3 / Vanilla JavaScript (ES Modules) بتصميم متجاوب يدعم اللغة العربية (RTL) وهوية بصرية برتقالية (#ea580c).
حالة المشروع (Portfolio Snapshot / Archive):
تم تجميد هذا المشروع كمرجع في معرض الأعمال (Portfolio) بعد إتمام بناء المعمارية والواجهة الأمامية ونشرها على Render (Mpook--2)، وذلك للانتقال للتركيز على مشاريع أخرى (نظام إدارة المقررات الجامعية وتدريب Excel / Odoo ERP).

المميزات الأساسية (Key Features)
إدارة الاستفسارات والحلول (Queries): إنشاء وتصفح الاستفسارات المنطقية والبرمجية مع عرض مقسّم (Pagination) ودعم وضع القراءة فقط للزوار.
المقالات والمدونات (Blogs & Articles): قسم مخصص لتصفح المقالات والتدوينات التقنية المركّزة.
المصادقة والأمان (Authentication): نظام تسجيل دخول متكامل باستخدام JSON Web Tokens (JWT) عبر djangorestframework-simplejwt مع دعم تحديث التوكن (refresh).
الملف الشخصي (Profile): عرض وإدارة بيانات المستخدم المسجّل.
واجهات مهيأة للإنتاج: دعم django-cors-headers لربط النطاقات المنفصلة، ودعم django-filter للبحث والتصفية، بالإضافة إلى تحديد معدلات الطلبات (Throttling).
تجربة مستخدم عربية (RTL): تصميم متجاوب للهاتف وسطح المكتب بهوية موحدة وشعار SVG مخصص.
التقنيات المستخدمة (Tech Stack)
الواجهة الخلفية (Backend)
Python 3
Django
Django REST Framework (DRF)
SimpleJWT (rest_framework_simplejwt)
django-cors-headers
django-filter
Gunicorn (للنشر في بيئة الإنتاج)
الواجهة الأمامية (Frontend)
HTML5 & CSS3 (متغيرات CSS، تصميم متجاوب، دعم RTL)
Vanilla JavaScript (ES Modules)
النشر والأدوات (Deployment & Tools)
Render (Static Site للواجهة الأمامية، Web Service للباك إند)
Git & GitHub
REST Client (api.http) لاختبار نقاط النهاية يدوياً داخل VS Code
البنية التنظيمية للمشروع (Project Structure)
text

Copy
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
نقاط النهاية الرئيسية (API Endpoints)
المسار (Endpoint)	الطريقة (Method)	الوصف	المصادقة
/api/token/	POST	تسجيل الدخول والحصول على access و refresh token	لا
/api/token/refresh/	POST	تجديد الـ access token باستخدام الـ refresh token	لا
/queries/	GET	استعراض الاستفسارات مع التصفح (Pagination)	لا
/queries/	POST	إضافة استفسار جديد	نعم (JWT)
/admin/	GET	لوحة تحكم Django Admin	صلاحية Admin
التشغيل المحلي (Local Setup)
1. استنساخ المستودع
bash

Copy
git clone https://github.com/bdalatykhald00-glitch/Mpook-.git
cd Mpook-
2. إعداد وتشغيل الواجهة الخلفية (Backend)
bash

Copy
# إنشاء وتفعيل البيئة الافتراضية
python3 -m venv venv
source venv/bin/activate

# تثبيت المتطلبات
pip install -r requirements.txt

# تطبيق الترحيلات وتشغيل الخادم
python manage.py migrate
python manage.py runserver
سيعمل الخادم المحلي على: http://127.0.0.1:8000

3. تشغيل الواجهة الأمامية (Frontend)
افتح طرفية جديدة داخل مجلد المشروع وشغّل خادماً ثابتاً:

bash

Copy
cd mpook_ui
python3 -m http.server 5500
ثم افتح المتصفح على: http://localhost:5500/index.html

ملاحظة: تأكد من ضبط API_BASE_URL داخل mpook_ui/js/config.js ليشير إلى http://127.0.0.1:8000 عند التشغيل المحلي.

النشر والربط على Render (Deployment)
المشروع مصمم للعمل كخدمتين منفصلتين على Render:

الواجهة الأمامية (Static Site):
Publish Directory: mpook_ui
Build Command: (يُترك فارغاً)
الواجهة الخلفية (Web Service):
Runtime: Python 3
Build Command: pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput
Start Command: gunicorn <project_name>.wsgi:application
المتغيرات والإعدادات المطلوبة للإنتاج
في Render Environment Variables للباك إند:
SECRET_KEY
DEBUG=False
ALLOWED_HOSTS (يشمل نطاق خدمة الـ Web Service)
في ملف mpook_ui/js/config.js:
تحديث API_BASE_URL من http://127.0.0.1:8000 إلى رابط خدمة الباك إند الحية على Render (بدون / في النهاية).
في settings.py:
إضافة رابط الـ Static Site إلى CORS_ALLOWED_ORIGINS (أو استخدام CORS_ALLOW_ALL_ORIGINS = True أثناء التجربة).
استكشاف الأخطاء الشائعة (Troubleshooting)
ظهور رسالة Failed to fetch في المتصفح:
تأكد من أن API_BASE_URL في mpook_ui/js/config.js يشير إلى رابط الخادم الصحيح (المحلي أو Render) وليس 127.0.0.1:8000 في نسخة الإنتاج.
تأكد من وجود 'corsheaders' في INSTALLED_APPS ووضع corsheaders.middleware.CorsMiddleware في أعلى MIDDLEWARE قبل CommonMiddleware.
تحقق من تبويب Network في أدوات المطور لمعرفة ما إذا كان الخطأ بسبب CORS أو رفض الاتصال.
الترخيص والمطور
تم تطوير هذا المشروع بواسطة Abdelaati Khalid كجزء من معرض أعمال تطوير الواجهات الخلفية (Backend Development).