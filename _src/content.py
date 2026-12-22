# -*- coding: utf-8 -*-
"""كل نصوص الموقع هنا. عدّل النص ثم شغّل: python3 _src/build.py
Every string is (Arabic, English)."""

SERVICES = {
 'pos': dict(slug='cashier-system',
  name=('نظام كاشير', 'Cashier system'),
  plural=('أنظمة الكاشير والمخازن', 'Cashier & POS systems'),
  short=('بيع ومخزون وديون زبائن، ويكمل شغله لو انقطع الإنترنت.', 'Sales, stock and customer debts that keep running when the internet drops.'),
  line=('بيع بدون إنترنت، فواتير عربية', 'Offline sales, Arabic receipts'),
  title=('نظام كاشير ومخازن يعمل بدون إنترنت في العراق | علي عباس', 'Offline POS & Cashier Systems in Iraq | Ali Abbas'),
  desc=('نظام كاشير ومخازن للمحلات وتجار الجملة في العراق: بيع بدون إنترنت، فواتير حرارية بالعربي، ديون الزبائن، وربط الميزان. برمجة علي عباس، كربلاء.', 'Offline-first cashier and inventory systems for shops and wholesalers in Iraq: Arabic thermal receipts, customer debts, scale integration.'),
  h1=('نظام كاشير يبيع حتى لو انقطع الإنترنت', 'A cashier system that sells with or without internet'),
  lead=('أبني أنظمة بيع ومخازن للمحلات وتجار الجملة. كل محطة كاشير تحفظ بياناتها على جهازها، فالبيع والطباعة ما يوقفون بسبب الشبكة.',
        'I build sales and stock systems for shops and wholesalers. Every cashier station keeps its data on its own machine, so selling and printing never wait for the network.'),
  incl_h=('شنو يشمل النظام', 'What the system covers'),
  incl=[
   (('بيع بدون إنترنت', 'Selling offline'), ('قاعدة بيانات محلية داخل كل جهاز. الإنترنت مو شرط للبيع ولا للطباعة.', 'A local database on each machine. Neither selling nor printing needs a connection.')),
   (('فواتير بالعربي', 'Arabic receipts'), ('طباعة حرارية 80 ملم من اليمين لليسار، وفواتير A4 لتجارة الجملة.', 'Right-to-left 80 mm thermal printing, plus A4 invoices for wholesale.')),
   (('مخزون وديون', 'Stock and debts'), ('الفاتورة والمخزون ودين الزبون تتحدث بعملية واحدة، فما يصير فرق بين الحسابات.', 'The invoice, the stock and the customer balance update in one transaction, so the numbers stay in agreement.')),
   (('أكثر من كاشير', 'Several stations'), ('مزامنة مشفّرة بين المحطات عبر USB أو الشبكة المحلية، بدون تكرار الفواتير.', 'Encrypted sync between stations over USB or the local network, without duplicate invoices.')),
   (('ربط الميزان', 'Scale integration'), ('الوزن يوصل للفاتورة مباشرة من ميزان RS232 أو USB.', 'Weight goes straight onto the invoice from an RS232 or USB scale.')),
   (('مرتجعات وسجل تدقيق', 'Refunds and audit trail'), ('المرتجع ينحسب بسعر وقت البيع، وكل حركة مسجلة.', 'Refunds use the price at the time of sale, and every action is recorded.')),
  ],
  case_h=('تاجر عطور بالجملة في الشورجة', 'A perfume wholesaler in Shorja, Baghdad'),
  case=[
   ('كان يشتغل ورقي ويسجل بالإكسل. تجارة العطور بالجملة تبيع بالكيلو وبالنص وبالربع وبأحجام المليلتر، والسعر بالدولار، والزبون أحياناً عليه حساب سابق. لهذا انبنت شاشة البيع حول هالتفاصيل بدل قالب جاهز.',
    'He used to work on paper and keep records in Excel. Wholesale perfume sells by the kilo, the half, the quarter and by millilitre sizes, priced in dollars, often to customers who already carry a balance. The checkout screen was built around those details instead of a ready-made template.'),
   ('الكاشير يبحث بالاسم أو الكود، يختار الحجم، ويطبع الوصل باختصارات لوحة المفاتيح. الحساب السابق والواصل والباقي بالذمة كلها ظاهرة بنفس الشاشة.',
    'The cashier searches by name or code, picks a size and prints with keyboard shortcuts. The previous balance, the amount paid and what is still owed all sit on the same screen.'),
  ],
  shot='pos',
  faq=[
   (('هل يشتغل النظام بدون إنترنت؟', 'Does it work without internet?'), ('نعم. كل محطة تبيع وتطبع من قاعدة بيانات محلية على جهازها، والإنترنت مو شرط.', 'Yes. Each station sells and prints from a local database on its own machine, so internet is not required.')),
   (('أقدر أشغّل أكثر من جهاز كاشير؟', 'Can I run more than one cashier station?'), ('نعم. المحطات تتزامن بينها عبر USB أو الشبكة المحلية، والمزامنة مشفّرة وما تكرر الفواتير.', 'Yes. Stations sync over USB or the local network. The sync is encrypted and does not duplicate invoices.')),
   (('يطبع بالعربي على الطابعة الحرارية؟', 'Does it print Arabic on a thermal printer?'), ('نعم، طباعة عربية من اليمين لليسار على ورق 80 ملم، وأيضاً فواتير A4.', 'Yes, right-to-left Arabic on 80 mm paper, and A4 invoices too.')),
   (('شكد يكلف نظام الكاشير؟', 'How much does a cashier system cost?'), ('حسب عدد المحطات والطابعات والميزات اللي تحتاجها. نتفق على نطاق عمل مكتوب مع الكلفة قبل ما أكتب أي كود.', 'It depends on the stations, printers and features you need. We agree on a written scope with the cost before I write any code.')),
  ]),
 'mob': dict(slug='mobile-apps',
  name=('تطبيق موبايل', 'Mobile app'),
  plural=('تطبيقات الموبايل', 'Mobile apps'),
  short=('تطبيق واحد لأندرويد و iPhone، من التصميم لحد النشر على المتجرين.', 'One app for Android and iPhone, from the first screen to both stores.'),
  line=('أندرويد و iPhone، نشر على المتجرين', 'Android and iPhone, both stores'),
  title=('برمجة تطبيقات أندرويد و iPhone في العراق | علي عباس', 'Flutter App Development in Iraq | Ali Abbas'),
  desc=('برمجة تطبيقات موبايل بـ Flutter لأندرويد و iOS مع النشر على Google Play و App Store ودعم كامل للعربية. علي عباس، مهندس برمجيات في كربلاء.', 'Flutter apps for Android and iOS, released on Google Play and the App Store with full Arabic support. Ali Abbas, software engineer in Karbala.'),
  h1=('تطبيقك على Google Play و App Store', 'Your app on Google Play and the App Store'),
  lead=('أبني تطبيقات أندرويد و iPhone بتقنية Flutter: الواجهة والخادم وقاعدة البيانات، ثم أرفعها على المتجرين وأتابعها بعد الإطلاق.',
        'I build Android and iPhone apps with Flutter: the interface, the backend and the database. Then I release them on both stores and look after them once they are live.'),
  incl_h=('شنو يشمل التطبيق', 'What you get'),
  incl=[
   (('أندرويد و iOS سوا', 'Android and iOS together'), ('كود واحد بـ Flutter يطلع تطبيقين، فالميزة الجديدة توصل للجهازين.', 'One Flutter codebase produces both apps, so a new feature reaches both platforms.')),
   (('عربي وإنجليزي', 'Arabic and English'), ('واجهات مصممة من اليمين لليسار من البداية، مو ترجمة مضافة بالأخير.', 'Screens designed right-to-left from the start, not translated at the end.')),
   (('يشتغل بدون شبكة', 'Works without a network'), ('التطبيق يحفظ البيانات محلياً ويكمل شغله لو ضعف الاتصال.', 'Data is kept on the device, so the app carries on when the connection is weak.')),
   (('خادم وقاعدة بيانات', 'Backend and database'), ('خوادم Supabase وواجهات API مع تسجيل دخول OAuth.', 'Supabase backends and APIs, with OAuth sign-in.')),
   (('إصدارات آمنة', 'Safe releases'), ('اختبارات آلية وتحكم بالنسخ قبل ما يوصل التحديث للمستخدمين.', 'Automated tests and version gating before an update reaches users.')),
   (('النشر على المتجرين', 'Store release'), ('التوقيع والرفع عبر Google Play Console و App Store.', 'Signing and submission through Google Play Console and the App Store.')),
  ],
  case_h=('ThetaLook، منشور على المتجرين', 'ThetaLook, live on both stores'),
  case=[
   ('ThetaLook تطبيق عناية بالبشرة بالذكاء الاصطناعي: تحليل بشرة، روتين مخصص، متجر مع تتبع الطلبات، ومجتمع مع مراسلة. منشور على Google Play و App Store.',
    'ThetaLook is an AI skincare app: skin analysis, personalised routines, a shop with order tracking and a community with messaging. It is live on Google Play and the App Store.'),
   ('دوري ضمن الفريق: أبني وأطلق ميزات التطبيق بـ Flutter، وأدير خادم Supabase في بيئة التشغيل، وأتابع جودة كل إصدار.',
    'My part in the team: I build and ship the Flutter features, run the Supabase backend in production and own release quality.'),
  ],
  shot='theta',
  faq=[
   (('أحتاج تطبيقين، واحد لأندرويد وواحد للآيفون؟', 'Do I need separate Android and iPhone apps?'), ('لا. Flutter يبني التطبيقين من كود واحد، وتنشر كل نسخة على متجرها.', 'No. Flutter builds both from one codebase, and each version is published to its own store.')),
   (('ترفع التطبيق على Google Play و App Store؟', 'Do you publish to Google Play and the App Store?'), ('نعم. التوقيع والرفع ومتابعة الإصدار جزء من الشغل، و ThetaLook منشور على الاثنين.', 'Yes. Signing, submission and release follow-up are part of the job, and ThetaLook is live on both.')),
   (('يدعم التطبيق العربية؟', 'Will the app support Arabic?'), ('نعم، عربي وإنجليزي مع اتجاه كامل من اليمين لليسار.', 'Yes, Arabic and English with full right-to-left layout.')),
   (('شكد يكلف التطبيق؟', 'How much does an app cost?'), ('حسب عدد الشاشات والميزات. نتفق على نطاق مكتوب مع الكلفة قبل البدء.', 'It depends on the screens and features. We agree on a written scope with the cost before starting.')),
  ]),
 'web': dict(slug='web-development',
  name=('موقع ويب', 'Website'),
  plural=('المواقع وتطبيقات الويب', 'Websites & web apps'),
  short=('مواقع شركات ولوحات تحكم ومنصات كاملة، مع الخادم وقاعدة البيانات.', 'Company sites, dashboards and full platforms, with the backend behind them.'),
  line=('موقع أو منصة مع لوحة تحكم', 'Site or platform with a dashboard'),
  title=('تصميم وبرمجة مواقع في كربلاء والعراق | علي عباس', 'Website & Web App Development in Iraq | Ali Abbas'),
  desc=('تصميم وبرمجة مواقع شركات ولوحات تحكم ومنصات ويب متجاوبة بالعربي والإنجليزي. علي عباس، مهندس برمجيات في كربلاء، العراق.', 'Company websites, admin dashboards and web platforms in Arabic and English. Built by Ali Abbas, software engineer in Karbala, Iraq.'),
  h1=('موقع أو منصة، من الواجهة لحد قاعدة البيانات', 'Websites and platforms, from the interface to the database'),
  lead=('أبني مواقع الشركات ولوحات التحكم والمنصات الكاملة. تتعامل ويا شخص واحد يعرف كل جزء من الموقع، من أول شاشة لحد التشغيل.',
        'I build company websites, admin dashboards and complete platforms. You deal with one person who knows every part of it, from the first screen to launch.'),
  incl_h=('شنو أبني', 'What I build'),
  incl=[
   (('مواقع شركات', 'Company websites'), ('موقع واضح وسريع يعرّف بشغلك ويوصل الزبون إلك مباشرة.', 'A clear, fast site that explains your work and brings the customer straight to you.')),
   (('لوحات تحكم', 'Admin dashboards'), ('بيانات وتقارير مباشرة بدل ملفات Excel المتفرقة.', 'Live data and reports in place of scattered Excel files.')),
   (('منصات كاملة', 'Full platforms'), ('حسابات مستخدمين ومحتوى وصلاحيات، مع الخادم خلفها.', 'User accounts, content and permissions, with the server behind them.')),
   (('واجهات API آمنة', 'Secure APIs'), ('REST API مع مصادقة JWT، تخدم الموقع والتطبيق سوا.', 'REST APIs with JWT authentication that serve a website and an app together.')),
   (('كل الشاشات', 'Every screen'), ('تصميم متجاوب مع الموبايل والتابلت والحاسوب.', 'Responsive on phones, tablets and desktops.')),
   (('عربي وإنجليزي', 'Arabic and English'), ('واجهات بالاتجاهين، من اليمين لليسار وبالعكس.', 'Interfaces that work right-to-left and left-to-right.')),
  ],
  case_h=('مواقع ومنصات بنيتها', 'Sites and platforms I have built'),
  case=[
   ('منظومة تحليل بيانات: أكثر من 10,000 سجل تجارة إلكترونية تمر عبر خادم FastAPI وتظهر في لوحة مبيعات ومنتجات مباشرة مبنية بـ Next.js.',
    'A data analytics pipeline: more than 10,000 e-commerce records pass through a FastAPI backend into a live revenue and product dashboard built with Next.js.'),
   ('منصة فيديوهات تعليمية متكاملة لعميل ضمن العمل الحر، ونظام ويب لإدارة الحملات مع فلترة حسب الخريطة.',
    'A full educational video platform for a freelance client, and a web system for running campaigns with map-based filtering.'),
  ],
  shot=None,
  faq=[
   (('يشتغل الموقع زين على الموبايل؟', 'Will the site work well on phones?'), ('نعم، كل موقع أبنيه متجاوب مع الموبايل والتابلت والحاسوب.', 'Yes. Every site I build is responsive on phones, tablets and desktops.')),
   (('أقدر أربط الموقع بتطبيق موبايل؟', 'Can the website share data with a mobile app?'), ('نعم. نفس الـ API وقاعدة البيانات تخدم الاثنين.', 'Yes. The same API and database can serve both.')),
   (('بأي تقنيات تشتغل؟', 'Which technologies do you use?'), ('React و Next.js و Tailwind CSS للواجهات، و Laravel و Node.js و FastAPI للخوادم.', 'React, Next.js and Tailwind CSS for interfaces; Laravel, Node.js and FastAPI for backends.')),
   (('شكد يكلف الموقع؟', 'How much does a website cost?'), ('حسب الصفحات والوظائف. نتفق على نطاق مكتوب مع الكلفة قبل البدء.', 'It depends on the pages and functions. We agree on a written scope with the cost before starting.')),
  ]),
 'desk': dict(slug='desktop-software',
  name=('برنامج سطح مكتب', 'Desktop software'),
  plural=('برامج سطح المكتب', 'Desktop software'),
  short=('أرشفة وسجلات وأدوات داخلية للمكاتب والمراكز الصحية والمحلات.', 'Archiving, records and internal tools for offices, clinics and shops.'),
  line=('أرشفة وسجلات وصلاحيات', 'Archiving, records, permissions'),
  title=('برامج أرشفة وإدارة للمكاتب والمراكز الصحية | علي عباس', 'Desktop & Archiving Software in Iraq | Ali Abbas'),
  desc=('برامج سطح مكتب للأرشفة الإلكترونية والسجلات بصلاحيات مستخدمين وتصدير PDF و Excel ونسخ احتياطي، تعمل بدون إنترنت. علي عباس، كربلاء.', 'Desktop programs for electronic archiving and records: user permissions, PDF and Excel export, backups, no internet needed. Ali Abbas, Karbala.'),
  h1=('برنامج أرشفة وإدارة يشتغل على حاسبتك', 'Archiving and records software that runs on your own computer'),
  lead=('أبني برامج داخلية للمكاتب والمراكز الصحية والمحلات. البيانات تبقى عندك على قاعدة محلية، وكل موظف يشوف اللي يخصه بس.',
        'I build internal programs for offices, clinics and shops. The data stays with you in a local database, and each employee sees only what they should.'),
  incl_h=('شنو يشمل البرنامج', 'What the program covers'),
  incl=[
   (('بدون إنترنت', 'No internet needed'), ('يشتغل على قاعدة بيانات محلية داخل المكان.', 'Runs on a local database inside your premises.')),
   (('صلاحيات لكل مستخدم', 'Permissions per user'), ('تحدد من يشوف ومن يعدل ومن يحذف.', 'You decide who can view, edit and delete.')),
   (('تصدير PDF و Excel', 'PDF and Excel export'), ('تقارير وسجلات جاهزة للطباعة أو الإرسال.', 'Reports and records ready to print or send.')),
   (('نسخ احتياطي', 'Backups'), ('نسخة من بياناتك حتى ما تضيع مع عطل الجهاز.', 'A copy of your data, so a broken machine does not mean lost records.')),
   (('سجل تدقيق', 'Audit trail'), ('كل إضافة أو تعديل مسجل: منو سواها وشوكت.', 'Every addition or change is recorded: who made it and when.')),
   (('تشفير AES-256', 'AES-256 encryption'), ('حماية للبيانات الحساسة على الجهاز.', 'Protection for sensitive data on the machine.')),
  ],
  case_h=('أرشفة إلكترونية لمركز صحي', 'Electronic archiving for a health centre'),
  case=[
   ('نظام وثائق لمركز صحي بصلاحيات حسب المستخدم، مع تصدير PDF و Excel ونسخ احتياطي وسجل تدقيق. مبني بـ Python و SQLite.',
    'A document system for a health centre with role-based access, PDF and Excel export, backups and an audit trail. Built with Python and SQLite.'),
  ],
  shot=None,
  faq=[
   (('يحتاج البرنامج إنترنت؟', 'Does the program need internet?'), ('لا، يشتغل على قاعدة بيانات محلية.', 'No, it runs on a local database.')),
   (('أقدر أحدد صلاحيات الموظفين؟', 'Can I limit what each employee sees?'), ('نعم، الصلاحيات تنحدد حسب المستخدم.', 'Yes, permissions are set per user.')),
   (('أقدر أطلع البيانات إلى Excel؟', 'Can I export the data to Excel?'), ('نعم، تصدير Excel و PDF.', 'Yes, to both Excel and PDF.')),
   (('شكد يكلف البرنامج؟', 'How much does it cost?'), ('حسب عدد الشاشات والمستخدمين. نتفق على نطاق مكتوب مع الكلفة قبل البدء.', 'It depends on the screens and users. We agree on a written scope with the cost before starting.')),
  ]),
}
ORDER = ['pos', 'mob', 'web', 'desk']

HOME = dict(
 title=('علي عباس | مبرمج تطبيقات ومواقع وأنظمة كاشير في كربلاء', 'Ali Abbas | Software Engineer in Karbala, Iraq'),
 desc=('علي عباس، مهندس برمجيات في كربلاء، العراق. أبني تطبيقات موبايل ومواقع ويب وبرامج سطح مكتب وأنظمة كاشير تعمل بدون إنترنت.', 'Ali Abbas is a software engineer in Karbala, Iraq. He builds mobile apps, websites, desktop software and offline cashier (POS) systems.'),
 role=('مهندس برمجيات في كربلاء. أبني تطبيقات ومواقع وأنظمة كاشير يعتمد عليها الشغل كل يوم.', 'Software engineer in Karbala. I build apps, websites and cashier systems that businesses rely on every day.'),
)

PROJECTS = [
 (('منظومة تحليل بيانات متكاملة', 'End-to-end data analytics pipeline'), ('أكثر من 10,000 سجل تجارة إلكترونية تمر عبر خادم FastAPI إلى لوحة مبيعات ومنتجات مباشرة.', 'More than 10,000 e-commerce records processed through a FastAPI backend into a live revenue and product dashboard.'), 'PostgreSQL, Docker, FastAPI, Pandas, Next.js'),
 (('لوحة جدار حماية ذكية', 'Smart firewall dashboard'), ('سجلات الجدار الناري وتنبيهات أمنية فورية من OPNsense بواجهة عربية.', 'Firewall logs and real-time security alerts from OPNsense, with an Arabic interface.'), 'Linux, PHP, OPNsense'),
 (('نظام أرشفة إلكترونية', 'Electronic archiving system'), ('نظام وثائق لمركز صحي بصلاحيات وتصدير ونسخ احتياطي وسجل تدقيق.', 'Document system for a health centre with role-based access, export, backups and an audit trail.'), 'Python, Tkinter, SQLite'),
 (('منصة فيديوهات تعليمية', 'Educational video platform'), ('منصة متكاملة لعرض الفيديوهات، بُنيت لعميل ضمن العمل الحر.', 'Full-stack video platform built for a freelance client.'), 'PHP, Node.js, REST API, JWT'),
 (('نظام إدارة حملات', 'Campaign management system'), ('نظام ويب لإدارة الحملات مع فلترة حسب الخريطة.', 'Web system for running campaigns, with map-based filtering.'), 'PHP, Node.js, MySQL, MongoDB'),
]

STEPS = [
 (('الفكرة', 'Brief'), ('مكالمة أو محادثة واتساب نحدد بيها شنو لازم يسوي البرنامج، منو يستخدمه وشوكت تحتاجه.', "A call or WhatsApp chat to pin down what the software must do, who will use it and when it's needed.")),
 (('التخطيط والتصميم', 'Plan and design'), ('نتفق على الشاشات والبيانات ونطاق عمل مكتوب ويا الكلفة، قبل ما أكتب أي كود. الاستشارة الأولى وخطة المشروع مجاناً، وتدفع بس إذا قررنا نبدأ.', 'We agree on the screens, the data and a written scope with a cost before I write any code. The first consultation and the project plan are free, and you pay only if we decide to start.')),
 (('التنفيذ', 'Build'), ('توصلك نسخ تجربها بنفسك أول بأول، حتى الملاحظات تجي بوقت مبكر مو بالأخير.', 'You get versions to try yourself along the way, so changes happen early instead of at the end.')),
 (('الإطلاق والدعم', 'Launch and support'), ('نشر على المتجر أو تنصيب بموقعك، شرح لفريقك، وإصلاحات بعد التشغيل.', 'Store release or on-site install, a walkthrough for your team, and fixes after go-live.')),
]

JOBS = [
 (('أكتوبر 2026 حتى الآن', 'Oct 2026 to present'), ('مهندس برمجيات، ThetaLook', 'Software Engineer, ThetaLook'), ('عقد عن بُعد. أبني وأطلق ميزات Flutter: المتجر، الشاشات المتجاوبة ومسارات المستخدم. أدير خادم Supabase في بيئة التشغيل وأحسّن استعلاماته، ومسؤول عن جودة الإصدارات من الاختبارات الآلية لحد توقيع التطبيق.', 'Remote contract. I build and ship Flutter features across the shop, responsive screens and user flows, run and tune the Supabase backend in production, and own release quality from automated tests to signing.')),
 (('أكتوبر 2025 إلى يونيو 2026', 'Oct 2025 to Jun 2026'), ('رئيس قسم تطوير الموبايل والويب، Iraq Tech', 'Head of Mobile & Web Development, Iraq Tech'), ('دوام كامل في كربلاء. قدت القسم ودورة التطوير كاملة لمنصات وتطبيقات العملاء، وحددت المعمارية، وأشرفت على المهندسين بتخطيط المهام ومراجعة الكود.', 'Full-time in Karbala. Led the division and the full development cycle for client platforms and apps, set the architecture, and managed engineers through planning and code review.')),
 (('يناير 2022 إلى مارس 2026', 'Jan 2022 to Mar 2026'), ('مهندس برمجيات مستقل', 'Freelance Software Engineer'), ('تطبيقات ويب متكاملة بـ PHP و Node.js، وواجهات REST API مؤمنة بـ JWT، وتحليل بيانات بـ Python، ودعم شبكات وأنظمة Linux.', 'Full-stack web apps in PHP and Node.js, REST APIs secured with JWT, data analysis in Python, and network and Linux support.')),
 (('نوفمبر 2022 إلى يونيو 2026', 'Nov 2022 to Jun 2026'), ('بكالوريوس تكنولوجيا المعلومات، جامعة كربلاء', 'BSc in Information Technology, University of Karbala'), ('من الطلبة الأوائل في الدفعة. شاركت بمشاريع في المعرض السنوي للكلية وفي مسابقات الهاكاثون.', "Ranked among the top students in the class, exhibited at the college's annual exhibition and competed in hackathons.")),
]

SKILLS = [
 (('الموبايل والواجهات', 'Mobile and frontend'), 'Flutter, Dart, Riverpod 2, Clean Architecture, React, Next.js, Tailwind CSS, React Native'),
 (('الخوادم و API', 'Backend and APIs'), 'Node.js, Python (FastAPI, Pandas, SQLAlchemy), PHP (Laravel), REST, JWT, OAuth'),
 (('قواعد البيانات', 'Databases'), 'PostgreSQL, Supabase, MySQL, SQLite, Drift, MongoDB'),
 (('السحابة والتشغيل', 'Cloud and DevOps'), 'Docker, Docker Compose, Linux, Bash, AWS, DigitalOcean, Google Play Console, App Store'),
 (('الشبكات والأمن', 'Network and security'), 'OPNsense, Wireshark, Cisco Packet Tracer, GNS3, VLANs, Routing, AES-256-GCM, SHA-256'),
 (('البيانات', 'Data'), 'Pandas, Matplotlib, Excel, Pivot Tables, Power Query, Recharts'),
]
CERTS = [('Ethical Hacker, Cisco', '2025'), ('Network Support and Security, Cisco', '2025'), ('Cybersecurity Essentials, Cisco', '2024'), ('Introduction to Cybersecurity, Cisco', '2024'), ('CCNA R&amp;S: Introduction to Networks, Cisco', '2024'), ('CCNA: Networking Essentials, Cisco', '2023'), ('English for IT 1, OpenEDG', '2023'), ('Python for Everybody, Coursera', '')]

FAQ = [
 (('وين تشتغل؟', 'Where do you work?'), ('أنا في كربلاء، وأشتغل ويا عملاء داخل العراق وعن بُعد من أي مكان.', 'I am based in Karbala and work with clients across Iraq and remotely anywhere.')),
 (('شكد يكلف المشروع؟', 'How much does a project cost?'), ('تعتمد على اللي تحتاجه. الاستشارة الأولى وخطة المشروع مجاناً، وبعدها نتفق على نطاق عمل مكتوب مع الكلفة. تدفع بس إذا قررنا نبدأ.', 'It depends on what you need. The first consultation and the project plan are free, then we agree on a written scope with the cost. You pay only if we decide to start.')),
 (('منو راح يشتغل على مشروعي؟', 'Who will work on my project?'), ('أنا. الواجهة والكود وقاعدة البيانات والإطلاق أشتغلها بنفسي، فتتعامل ويا شخص واحد من البداية للنهاية.', 'I will. I handle the interface, the code, the database and the launch myself, so you deal with one person throughout.')),
 (('شنو يصير بعد التسليم؟', 'What happens after delivery?'), ('أشرح النظام لفريقك وأصلح المشاكل اللي تظهر بعد التشغيل.', 'I walk your team through the system and fix issues that come up after go-live.')),
]

# ---------- قصة نظام الشورجة / the Shorja story ----------
STORY = dict(
 slug='cashier-system/shorja-perfume-wholesaler',
 crumb=('قصة نظام الشورجة', 'The Shorja system'),
 title=('من الإكسل إلى نظام كاشير: تاجر عطور في الشورجة | علي عباس', 'From Excel to POS: A Baghdad Perfume Wholesaler | Ali Abbas'),
 desc=('كيف انتقل تاجر عطور بالجملة في الشورجة ببغداد من الورق والإكسل إلى نظام كاشير يتزامن ويا المخزن، وليش كانت الطابعة أصعب جزء.', 'How a perfume wholesaler in Shorja, Baghdad moved from paper and Excel to a cashier system synced with the warehouse, and why the printer was the hard part.'),
 h1=('من الورق والإكسل إلى نظام كاشير واحد', 'From paper and Excel to one cashier system'),
 lead=('تاجر عطور بالجملة في سوق الشورجة ببغداد. كان يشتغل ورقي ويسجل بالإكسل، وهسه البيع والمخزون والديون بنظام واحد.',
       'A perfume wholesaler in the Shorja market, Baghdad. He worked on paper and kept records in Excel. Now sales, stock and customer debts live in one system.'),
 ba_h=('شنو تغير عنده', 'What changed for him'),
 ba=[
  (('الفاتورة', 'Invoice'), ('ورقية', 'On paper'), ('تنطبع بالعربي من النظام، وصل 80 ملم أو فاتورة A4', 'Printed in Arabic from the system, as an 80 mm receipt or an A4 invoice')),
  (('التسجيل', 'Records'), ('بالإكسل', 'In Excel'), ('الفاتورة تحدّث المخزون ودين الزبون بنفس اللحظة', 'The invoice updates the stock and the customer balance at the same moment')),
  (('مكان البيانات', 'Where data lives'), ('بين الورق والإكسل', 'Split between paper and Excel'), ('مرتبة كلها على حاسبة المخزن الرئيسية', 'All in order on the main warehouse computer')),
 ],
 ba_p=('الشغل صار أسرع، والمحطات تتزامن وحدها ويا المخزن.', 'Work got faster, and the stations stay in sync with the warehouse.'),
 pr_h=('أصعب شي كان الطابعة', 'The hard part was the printer'),
 pr=[
  ('مو قاعدة البيانات ولا المزامنة. التاجر ما كال شنو نوع طابعته، والطابعات الحرارية مو كلها تفهم العربي بنفس الطريقة. الحروف تطلع مقطعة، أو معكوسة، أو رموز.',
   "Not the database, not the sync. The client had not said which printer he owned, and thermal printers do not all handle Arabic the same way. Letters can come out disconnected, reversed or as symbols."),
  ('الحل كان طباعة ESC/POS مكتوبة خصيصاً لهذا النظام، حتى يطلع الوصل بالعربي من اليمين لليسار على ورق 80 ملم.',
   'The answer was ESC/POS printing written specifically for this system, so the receipt comes out in Arabic, right to left, on 80 mm paper.'),
  ('إذا تريد نظام كاشير، دزلي نوع الطابعة من أول رسالة. تلكاه عادةً على لاصق أسفل الطابعة، وصورة منه تكفي.',
   'If you want a cashier system, send me the printer model in your first message. It is usually on a sticker underneath, and a photo of it is enough.'),
 ],
 slip_note=('رسم توضيحي للوصل ببيانات تجريبية', 'Illustration of the receipt, with sample data'),
 sy_h=('ليش ما تتكرر الفواتير', 'Why invoices never double up'),
 sy=[
  ('كل محطة كاشير تبيع على قاعدة بيانات داخل جهازها، فما تنتظر الشبكة ولا الإنترنت. بعدها تتزامن ويا باقي المحطات عبر USB أو الشبكة المحلية، والنقل مشفّر.',
   'Each cashier station sells on a database inside its own machine, so it never waits for the network or the internet. It then syncs with the other stations over USB or the local network, and the transfer is encrypted.'),
  ('إذا وصلت نفس الفاتورة مرتين، تنحسب مرة وحدة. والفاتورة والمخزون ودين الزبون ينحفظون سوا، يا كلهم يا ولا واحد. فلو انطفت الكهرباء بنص العملية، ما يبقى رقم ناقص.',
   'If the same invoice arrives twice, it counts once. The invoice, the stock and the customer balance are saved together, all or nothing, so a power cut halfway through does not leave a number missing.'),
 ],
 ask_h=('شغلك يشبه شغله؟', 'Does your shop work like his?'),
 ask_p=('دزلي هاي الأربعة وأكدر أعطيك جواب واضح من أول محادثة:', 'Send me these four and I can give you a clear answer in the first conversation:'),
 ask=[('نوع الطابعة، أو صورة من اللاصق اللي أسفلها', 'The printer model, or a photo of the sticker underneath'),
      ('كم محطة كاشير تحتاج', 'How many cashier stations you need'),
      ('إذا عندك ميزان تريد تربطه', 'Whether you have a scale to connect'),
      ('شلون تسجل المبيعات والديون هسه', 'How you record sales and debts today')],
 more=('اقرأ القصة كاملة', 'Read the full story'),
)
