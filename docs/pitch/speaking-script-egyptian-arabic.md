# رفيق --- سكريبت عرض DEPI بأربع متحدثين

**مسار Software Testing · مشروع التخرج**

## الافتتاح --- علاء شحاتة (السلايدات 1--6)

### [SLIDE 1 --- الغلاف · 0:30]

صباح الخير. إحنا النهارده هنعرض مشروع رفيق --- Rafeek --- وهو platform
ثنائي اللغة لتوثيق الرعاية اليومية ومتابعتها، وده مشروع التخرج بتاعنا في
DEPI Software Testing track.

اسم رفيق معناه companion أو شخص بيساندك. ودي بالضبط الفكرة: نساعد مقدّمي
الرعاية إنهم يجمعوا ملاحظات كل يوم في مكان واحد، بحيث المعلومات المهمة
تفضل واضحة وسهل نرجعلها وقت تسليم المسؤولية لشخص تاني.

### [SLIDE 2 --- الفريق والمسؤوليات وGitHub · 1:15]

أنا علاء شحاتة، وكنت مسؤول عن قيادة المشروع. إبراهيم ركّز على الـ backend
الخاص بالـ daily notes، وكمان الـ validation والـ history contracts.
محمود اشتغل على تجربة مقدم الرعاية في الـ web app باستخدام React
وTypeScript، بما فيها الـ accessibility ودعم الـ RTL. ومحمد اشتغل على
الـ authentication والـ security والـ care plans والـ audit logging.

والـ supervisor بتاعنا هو مينا يونان، وشريك التدريب هو GlobalKnowledge.
وكود مجموعة DEPI الرسمي بتاعنا هو ONL5_SWD6_S2.

كمان استخدمنا GitHub كـ shared development workspace للفريق كله. كل واحد
كان بيشتغل على branch منفصل، وبعدها بنفتح Pull Requests، ونتابع الشغل من
خلال Issues، ونعمل review للتغييرات قبل ما ندمجها. بالطريقة دي كان عندنا
مصدر واحد موثوق للكود والتحديثات، وكل contribution كان واضح وممكن
نرجعله، والأهم إننا فضلنا متابعين شغل بعض وعلى نفس الصفحة بدل ما كل واحد
يشتغل في نسخة منفصلة.

### [SLIDE 3 --- المشكلة · 1:00]

الرعاية اليومية بيكون فيها تفاصيل وملاحظات صغيرة كتير، لكن التفاصيل دي
ساعات بتبقى متوزعة بين ورق ورسائل وذاكرة الشخص نفسه. ولما مقدم رعاية
يسلّم الحالة لشخص تاني، ممكن جزء من السياق يضيع أو ما يوصلش بشكل كامل.

ولو تسجيل الملاحظات مش موحّد، أو لو تعديل حصل من غير ما نعرف إيه اللي
اتغير، بيبقى صعب نرجع لتاريخ واضح ونفهم اللي حصل.

إحنا هنا مش بندّعي إن عندنا إحصائية بتقيس حجم المشكلة؛ إحنا بنشرح تحدي
التوثيق اللي النظام بتاعنا معمول علشان يساعد في التعامل معاه.

### [SLIDE 4 --- الحل · 1:00]

Rafeek مبني على workflow بسيط بيتكرر كل يوم. مقدم الرعاية بيسجل
الملاحظات في fields منظمة، ومعاها وصفه هو للموقف. التسجيل الأصلي بيفضل
محفوظ، وأي تصحيح بيتضاف بشكل منفصل وبيكون ليه trace واضح.

بعد كده مقدم الرعاية يقدر يرجع لتاريخ الشخص حسب التاريخ، ويشوف الملاحظات
والتعديلات اللي حصلت عليها.

الهدف إن عملية تسليم المسؤولية تبقى أوضح، وفي نفس الوقت مقدم الرعاية
يفضل هو المتحكم في التسجيل والمعلومات.

### [SLIDE 5 --- أهم الإمكانيات · 1:00]

الـ workflow الأساسي مدعوم بست إمكانيات. مقدم الرعاية يقدر يسجل أهم
ملاحظات اليوم، ويكتب بالعربي أو بالإنجليزي، ويبحث في timeline خاص بكل
recipient.

ولو احتاج يصحح معلومة، التسجيل الأصلي بيفضل موجود، والتصحيح بيتسجل بشكل
منفصل. كمان فيه medication tracking، بحيث بنسجل بيانات الدواء وأحداث
تناوله.

وفيه deterministic backend rules ممكن تطلع safety cues علشان مقدم
الرعاية يراجعها. لكن مهم نوضح إنها مش تشخيص طبي، ومش بديل عن رأي أو
تقييم المختص.

### [SLIDE 6 --- التكنولوجيا المستخدمة · 1:00]

الـ backend الأساسي معمول باستخدام Java 21 وSpring Boot 3.3.4. استخدمنا
Spring Security وJWT في الـ authentication، وSpring Data JPA وHibernate
في الـ persistence، وPostgreSQL لتخزين بيانات الـ backend، مع Flyway
لإدارة تغييرات الـ database schema. Maven مسؤول عن الـ build، وJUnit 5
عن تشغيل الاختبارات، وJaCoCo عن قياس الـ code coverage.

الـ web client معمول بـ React وTypeScript وبيتواصل مع الـ backend عن
طريق REST API. أما تطبيق Android فهو معمول بـ Kotlin وJetpack Compose،
وبيستخدم Room كـ standalone local-first database.

هنركّز في الجزء الجاي على Java، لأنها بتربط الـ application logic بطبقة
الـ database وباختبارات الـ backend.

------------------------------------------------------------------------

## ACT II --- علاء شحاتة: استراتيجية الاختبار (السلايدات 7--8)

### [SLIDE 7 --- معمارية التطبيق · 1:00]

**علاء:** «قبل ما نبص على classes بعينها، خلونا نفهم كل جزء في Rafeek
موجود فين وبيتعامل مع إيه. الـ connected web application عندنا ماشية في
مسار واضح: الـ React وTypeScript client بيبعت request للـ REST API؛ والـ
Java 21 وSpring Boot backend بيتأكد من هوية مقدم الرعاية، ويعمل
validation للطلب، ويطبّق قواعد الـ ownership والـ business logic، وبعد
كده يقرأ أو يكتب البيانات في PostgreSQL.

أما تطبيق Android فهو تطبيق منفصل، local-first، معمول بـ Kotlin وJetpack
Compose وبيستخدم Room. هو مش client تاني متصل بنفس Spring backend. في
الـ web workflow واختبارات الـ backend اللي هنعرضها النهارده، خلّوا
المسار في دماغكم كده: React → REST → Spring Boot → PostgreSQL.»

### [SLIDE 8 --- استراتيجية الاختبار · 1:15]

**علاء:** «إحنا بدأنا الاختبار بسؤال بسيط: إيه الحاجات اللي مينفعش تحصل
بشكل غلط؟ مينفعش مقدم رعاية يشوف بيانات مقدم رعاية تاني. والـ retry
مينفعش يعمل duplicate. وأي correction لازم ما يمسحش أو يستبدل الـ
original note من غير trace. وكمان أي تغيير في الـ repository لازم ما
يبوّظش الـ persistence. وأخيرًا، الـ browser workflow لازم يفضل قابل
للاستخدام بالعربي والإنجليزي، وعلى شاشات بأحجام مختلفة.

ومن هنا قسمنا الاختبارات لأربع طبقات بتكمل بعض. JUnit بيختبر الـ
business rules والـ backend persistence. Postman بيختبر الـ HTTP
contract الحقيقي، بما فيه الـ authentication والـ validation والـ
ownership. Selenium بيختبر تجربة المستخدم من خلال الـ browser.

إحنا ما اخترناش tools الأول وبعدين دورنا على حاجة نختبرها؛ بدأنا
بالمخاطر، وبعدها اخترنا الـ testing layer اللي تقدر تثبت كل requirement.

هسلّم دلوقتي لإبراهيم، وهيشرح إزاي تصميم الـ Java بيفصل المسؤوليات دي عن
بعض، وبعدها هيفتح الـ service ونمشي معاه في الكود.»

------------------------------------------------------------------------

## ACT III --- إبراهيم أحمد: تصميم وتنفيذ Java (السلايدات 9--10)

### [SLIDE 9 --- Java class diagram · 1:30]

**إبراهيم:** «شكرًا يا علاء. أنا اشتغلت على الـ daily-notes backend،
وخصوصًا الـ API والـ validation وطريقة الحفاظ على history بتاع السجلات.
الـ diagram ده بيوضح رحلة request إنشاء daily note جوه الـ Java
application.

في أول المسار عندنا NoteController، وده بيستقبل REST request وبعدها يسلّم
العملية لـ DailyNoteService. الـ service هي اللي بتنسّق الـ business
rules. وبتستخدم DailyNoteRepository علشان تقرأ وتكتب الـ entity. والـ
repository هنا interface، فبالتالي الـ service مش محتاجة تعرف تفاصيل الـ
SQL أو طريقة تنفيذ الـ persistence نفسها.

الـ DailyNote مرتبط بكل من caregiver وcare recipient. وكمان بيورّث الـ
common observation fields من ObservationColumns. والـ service بتستدعي
AuditService علشان تسجل audit event في نفس الـ transaction اللي بيتم
فيها الـ write بنجاح.

فيه 3 مفاهيم من الـ Object-Oriented Programming واضحين هنا.
Encapsulation بيخلّي حالة الـ entity متحكَّم فيها من خلال الـ class.
Inheritance بيسمح لـ DailyNote إنه يعيد استخدام الـ shared observation
fields. وAbstraction بتخلّي الـ repository يخفي تفاصيل الـ persistence.

الـ diagram متبسّط عن قصد، علشان نتابع المسار المهم بدل ما نقف عند كل
field موجود في التصميم.»

### [SLIDE 10 --- شرح DailyNoteService على الـ IDE · 2:30]

**إبراهيم --- اخرجوا من العرض وافتحوا الـ IDE.**

افتح الملف:

`backend/src/main/java/com/caregiver/notes/DailyNoteService.java`

**إبراهيم:** «تعالوا نمشي مع بعض في الـ create path. أول حاجة، create()
بتجيب الـ caregiver ID من الـ authenticated application context. يعني
الـ request نفسه مش من حقه يحدد الـ owner عن طريق إنه يبعت caregiver ID
في الـ body. ودي security boundary مهمة جدًا.

بعد كده الـ service بتعمل validation لتاريخ الـ note، وبتعمل
normalization للـ idempotency key. وبعدين بتدور إذا كان فيه request بنفس
الـ key اتنفّذ قبل كده. لو نفس الـ request كان اتعمله commit بالفعل،
ممكن نرجّع نفس النتيجة الموجودة. لكن لو حد استخدم نفس الـ key مع payload
مختلف، بنرفض التعارض.

لو دي عملية جديدة، الـ service بتتأكد إن الـ recipient تابع لنفس الـ
authenticated caregiver وإنه active. بعد كده بتحفظ الـ note وبتسجل الـ
audit event في نفس write transaction. ودي نقطة مهمة: عايزين الـ record
والـ audit event ينجحوا أو يفشلوا مع بعض، مش يبقوا عمليتين منفصلتين
بنتائج مختلفة.

بصوا كمان على recoverCreate(). ممكن requestين متطابقين يوصلوا في نفس
اللحظة تقريبًا. هنا الـ unique constraint في الـ database هي اللي بتحسم
مين الـ write اللي هينجح. الـ request اللي خسر مش بيكرر الـ insert بشكل
عشوائي؛ الـ service بتعمل fresh read. لو الـ payload مطابق، بترجع
النتيجة اللي اتعملها commit. ولو مختلف، بترجع conflict.

وفي الآخر، append() بتضيف addendum منفصل للـ note. مش بتعمل overwrite
للـ original daily note. وده بيدينا correction path نقدر نتتبعه ونراجع
تاريخه.

إذن الـ class دي بتجمع مع بعض authenticated identity، والـ validation،
والـ ownership، والـ safe retries، والـ persistence، والـ audit. وده
السبب إننا بنختبر الـ service دي بأكتر من مستوى.»

**[ارجعوا للعرض --- وبعدها سلّموا لمحمد.]**

------------------------------------------------------------------------

## ACT IV --- محمد حمدان: قاعدة البيانات والـ ERD (السلايدات 11--12)

### [SLIDE 11 --- نظرة عامة على قاعدة البيانات · 0:45]

**محمد:** «الجزء الأساسي اللي اشتغلت عليه كان في الـ backend والـ
security، ومن ضمنه الـ authentication والـ authorisation والـ care plans
والـ audit logging. وأنا هشرح قاعدة البيانات من زاوية الـ ownership
وسلامة البيانات.

استخدمنا PostgreSQL كـ relational database للـ connected web
application. Spring Data JPA وHibernate بيعملوا mapping بين Java
entities والـ database tables. وFlyway بيدير الـ versioned migrations،
علشان تغييرات الـ schema تتطبق بطريقة منظمة وممكن نكررها بنفس النتيجة.

كمان الـ foreign keys والـ uniqueness constraints والـ transactions
بيساعدوا في حماية العلاقات ومنع الـ inconsistent writes.

الـ backend schema بالكامل فيه 12 table. السلايد الجاي بيركّز على 9
tables أساسية علشان العلاقات تبقى واضحة وسهلة في الشرح.»

### [SLIDE 12 --- PostgreSQL ERD · 1:15]

**محمد:** «نبدأ من الـ caregiver. كل caregiver بيكون مسؤول عن care
recipients، والسجلات الخاصة بكل recipient بتفضل مرتبطة بنفس الـ
caregiver. وكل recipient عنده daily notes وcare-plan versions وسجلات
الأدوية الخاصة بيه.

الـ daily note بتمثل التسجيل الأصلي لملاحظات recipient في تاريخ معين.
وأي تغييرات بعد كده بنمثلها بشكل منفصل من خلال addenda وcorrection
batches وevents. وده مهم، لأن التصحيح المفروض يكون traceable بدل ما نغيّر
التسجيل الأصلي من غير ما نسيب أثر.

كمان medication intake events بتكون مرتبطة بالـ medication والـ
recipient، والـ audit events بتسجل العمليات المهمة اللي بتحصل على
البيانات.

الـ ERD ده بيوضح الـ 9 tables الأساسية والعلاقات بينهم، مش كل تفاصيل
الـ 12 table الموجودة في الـ backend schema.»

------------------------------------------------------------------------

## ACT V --- علاء شحاتة: نتائج الجودة والـ TDD (السلايد 13)

### [SLIDE 13 --- نتائج الاختبار والـ coverage · 1:30]

**علاء:** «بعد ما شفنا التصميم والـ data model، خلونا نبص على الأدلة اللي
بتأكد إن السلوك ده متغطّي بالاختبارات.

الـ backend JUnit regression suite وصلت لـ 700 test ناجحين، من غير
failures أو errors. وده إجمالي suite متراكم، مش 700 test زيادة على
الأمثلة اللي هنشوفها بعد شوية.

بالنسبة للـ code coverage، JaCoCo سجّل 93.2% line coverage، و92.5%
instruction coverage، و76.5% branch coverage، و93.8% method coverage،
و99.5% class coverage.

بالنسبة لأسلوب الشغل، اتعلمنا test-first development من خلال DEPI
initiative classes، وطبقنا الفكرة في أجزاء من المشروع: بنحدد expected
behaviour، ونكتب test يثبت المطلوب، وبعدها ننفذ ونرجع نشغّل الاختبارات.

مش معنى كده إن كل test تاريخيًا اتكتب قبل implementation؛ لكن الـ
test-first كان practice استخدمناه واتعلمنا منه، والـ regression suite
ساعدتنا نحافظ على السلوك مع التعديلات.

بعد كده هنشوف مثالين: الأول business logic test، والتاني database
integration test.»

------------------------------------------------------------------------

## ACT VI --- عروض الاختبارات العملية (السلايدات 14--18)

### [SLIDE 14 --- JUnit business logic test · 1:30]

**محمد --- اخرج من العرض وافتح الـ IDE.**

افتح:

`backend/src/test/java/com/caregiver/notes/safety/SafetySignalEvaluatorTest.java`

**محمد:** «هنا هنشوف unit test للـ SafetySignalEvaluator. الفكرة إننا
بنفصل الـ business logic عن أي database أو external service، ونختبر
الـ deterministic rules بشكل مباشر.

الاختبار بيغطي حالات مختلفة للـ observations، وبيتأكد إن الـ evaluator
بيطلع النتيجة المتوقعة لكل combination. كمان بنختبر boundary cases،
والـ missing values، وإن القيم اللي مش متاحة ما تتحولش لاستنتاج غير
موجود في البيانات.

الـ evaluator ممكن يطلع safety cue تساعد مقدم الرعاية يراجع الملاحظة،
لكن ده مش medical diagnosis، ومش بديل عن clinical assessment.

خلّوا بالكم إن الاختبار هنا مش بيختبر Spring أو PostgreSQL؛ هو مركز على
صحة الـ decision logic نفسها.»

**شغّلوا الأمر من repository root:**

`mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test`

**[اعرضوا نتيجة JUnit الناجحة، وبعدها ارجعوا للعرض.]**

### [SLIDE 15 --- JUnit database integration test · 1:45]

**إبراهيم --- اخرج من العرض.**

شغّل الأمر ده من الـ repository root:

`mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test`

**إبراهيم:** «في المثال اللي فات اختبرنا الـ business logic من غير ما
نحتاج قاعدة بيانات. هنا بقى بنختبر إن طبقة الـ persistence بتحفظ
البيانات وترجعها بالشكل الصحيح.

الاختبار بيبدأ Spring JPA test context، وبيستخدم Flyway migrations على
H2 database مع PostgreSQL compatibility mode، ودي قاعدة بيانات معزولة
للاختبار.

الـ test بتنشيء caregiver وrecipient وmedication، وبعدها بتحفظ intake
event. بنعمل flush للـ database، وبعدها بنمسح الـ persistence context،
وبعدين نحمّل الـ event من جديد.

بعد كده بنتأكد إن الـ caregiver والـ recipient والـ medication
references لسه محفوظين صح، ومعاهم intake state وverification state والـ
timestamps.

وفيه حالات تانية بتتأكد إن قيم TAKEN وMISSED وUNSURE بتفضل مختلفة عن
بعض، وإن الـ verification state بتتخزن بشكل منفصل عن حالة تناول الدواء
اللي تم الإبلاغ عنها.

كده عندنا دليل إن الـ mapping والـ repository شغالين صح بعد دورة حفظ
واسترجاع فعلية من قاعدة البيانات. وخلّوا بالكم إن الاختبار بيستخدم test
database معزولة، مش قاعدة البيانات الخاصة بالـ live web demo.»

**[اعرضوا نتيجة الاختبار الناجحة، وبعدها ارجعوا للعرض.]**

### [SLIDE 16 --- اختبار الـ API باستخدام Postman · 2:15]

**علاء --- اخرج من العرض واستخدم Postman Desktop Collection Runner.**

**علاء:** «دلوقتي هنطلع مستوى أبعد ونختبر الـ HTTP API من خلال Postman.
الفرق هنا إننا مش بننادي Java method بشكل مباشر؛ إحنا بنبعت requests من
خلال الـ API boundary الفعلية.

هنعمل import للـ Rafeek collection، ونحدد قيمة baseUrl علشان تشير للـ
local backend origin، وبعدها نشغّل الـ 8 folders بالترتيب المتوثق بتاعهم.
الـ requests بتنشئ وبتعيد استخدام tokens وresource IDs، علشان كده مش
بنغيّر ترتيب تشغيلها.

الـ collection بتغطي authentication وrecipients وdaily notes
وmedications وsafety signals وcare plans والـ optional BYOK path
واختبارات الـ security.

وفي نقطة مهمة: نجاح الـ API test مش معناه دايمًا إن الـ HTTP response
لازم يكون 200. مثلًا، لو request المفروض يترفض بسبب عدم وجود
authentication، فرجوع 401 يعتبر نتيجة صحيحة. ومحاولة الوصول لبيانات مش
من حق المستخدم ممكن ترجع 404 بشكل صحيح. والـ conflict أو الـ invalid
payload ممكن يرجعوا 409 أو 422.

الاختبار بيعتبر ناجح لما الـ actual response يطابق الـ API contract
المتوقع.

ركزوا معايا في اختبارات caregiver isolation: مقدم رعاية تاني، ببيانات
synthetic، المفروض ما يقدرش يقرأ أو يعدّل سجلات مقدم الرعاية الأول.

إحنا بنستخدم disposable database وsynthetic data بس. والـ CI workflow
بيشغّل الـ collection بشكل headless باستخدام Newman؛ لكن العرض اللي
بنعمله هنا هو من خلال Postman Desktop Collection Runner.»

**ملاحظة خاصة بنتائج التشغيل:** الـ dedicated Postman CI job بتاريخ 3
ديسمبر نجح في 95 request و95 test script و129 assertion، من غير
failures. دي نتيجة الـ CI، ومش معناها إننا بننسب نفس النتيجة للـ live
run اللي بيحصل قدامكم دلوقتي. اعرضوا النتيجة الفعلية اللي تظهر في
Collection Runner.

**[شغّلوا الـ collection أو اعرضوا الـ prepared run summary، وبعدها
ارجعوا للعرض.]**

### [SLIDE 17 --- عرض Selenium للـ Browser · 2:00]

**محمود --- اخرج من العرض.**

**محمود:** «أنا اشتغلت على تجربة مقدم الرعاية في الـ React وTypeScript،
بما فيها الـ bilingual interface والـ accessibility ودعم الـ
right-to-left.

استخدمنا Selenium علشان نختبر تجربة الـ browser بالشكل اللي المستخدم
بيشوفها فعلًا.

عندنا Java Selenium suite فيها 27 scenario. والاختبارات بتشتغل
بالإنجليزي والعربي، وعلى 4 أحجام للشاشة: 1280 و768 و390 و320 CSS pixels.
وده بيدينا 8 profiles مختلفة للغة وحجم الشاشة.

في الـ live demo هنشغّل سيناريو MT-14، الخاص بفقدان تأكيد العملية وبعدها
إعادة المحاولة. ركزوا إزاي الـ browser بيتعامل مع الـ retry من غير ما
ينفّذ نفس الإجراء مرتين بالغلط.»

شغّل من المسار `docs/testing/selenium`.

**Windows PowerShell:**

```powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
```

**Linux/macOS:**

```bash
./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
```

نتيجة الـ 216 pass التاريخية اتسجلت على revision محدد من التطبيق، وهو
`30b01f08…`، بتاريخ 2 ديسمبر. ما نقدّمش النتيجة دي على إنها تشغيل على الـ
current branch.

**[اعرضوا حركة الـ browser ونتيجة JUnit/Surefire، وبعدها ارجعوا
للعرض.]**

### [SLIDE 18 --- سجل العيوب وتقرير الـ PDF الرسمي · 2:00]

**محمود --- افتح ملف الـ defects PDF.**

افتح:

`docs/testing/rafeek-defects-report.pdf`

**محمود:** «الاختبار مش بس إننا نعرض نتائج خضراء وناجحة. لازم كمان
نوثّق المشاكل بوضوح، علشان أي developer تاني يقدر يفهمها ويعيد تنفيذ
خطوات ظهورها، وبعدها يتأكد إن الإصلاح نجح.

التقرير فيه 14 finding متوثقين. 12 منهم حالتهم Fixed and Verified، و2
حالتهم Closed مع توضيح الـ remaining limitations الخاصة بيهم. والفرق هنا
مهم: كلمة Closed مش معناها تلقائيًا إن المشكلة اتصلحت بالكامل.

خلونا نبص على DEF-004 كمثال. كان فيه مشكلة بتحصل لما نعمل typed
correction على note فيها observation حالتها Not recorded؛ وده كان بيؤدي
لظهور HTTP 500 response.

التقرير موثّق فيه الـ affected component، والـ setup، وخطوات إعادة ظهور
المشكلة، والـ expected behaviour والـ actual behaviour، والـ evidence،
والـ root cause، والإصلاح، وطريقة التحقق منه.

الإصلاح كان عن طريق canonicalisation لحالات الـ null observations،
واتعمله verification من خلال 18 من 18 focused controller tests، وكمان
الـ backend suite المكونة من 700 test.

إحنا هنا بنعرض تقرير تاريخي لمشكلة تم إصلاحها، مش بنحاول نظهر إن المشكلة
القديمة لسه موجودة. الهدف من الـ PDF إن المشكلة وطريقة حلها يفضلوا
موثقين وقابلين للتتبع. وباقي التقارير بتغطي مشاكل اتوجدت في الـ backend
والـ Android والـ web والـ API.»

**[وضّحوا شكل التقرير والـ status، ومن غير ما تعيدوا إظهار المشكلة
القديمة بشكل متعمد.]**

------------------------------------------------------------------------

## ACT VII --- علاء شحاتة: العرض العملي للـ Web Application (السلايد 19)

### [SLIDE 19 --- Live Web Application Demo · 4:15]

**علاء --- اخرج من العرض وافتح الـ prepared web application.**

**علاء:** «إحنا شفنا المعمارية، والتنفيذ، والاختبارات. دلوقتي هنجمع
الأجزاء دي مع بعض ونشوف التطبيق نفسه وهو شغال.

ده الـ connected web client، وماشي في نفس المسار اللي شرحناه قبل كده:
React → REST API → Spring Boot → PostgreSQL.

هستخدم caregiver وrecipient مجهزين ببيانات synthetic. أول حاجة هعمل sign
in. بعد كده هختار الـ recipient، وأسجل daily note قصيرة بملاحظات
تجريبية. هعمل save، وبعدها هرجع للـ recipient history علشان أسترجع الـ
note.

دلوقتي هضيف correction. أهم حاجة عايزكم تلاحظوها هي اللي بيحصل بعد كده:
لما أفتح الـ history مرة تانية، الـ original daily note لسه موجودة زي ما
هي. والـ correction ظاهرة بشكل منفصل وليها history نقدر نتتبعه.

يعني إحنا مش بنعمل overwrite للتسجيل الأصلي بشكل يخفي اللي كان مكتوب قبل
كده.

وده جوهر الفكرة في Rafeek: مقدم الرعاية يقدر يسجل اللي لاحظه، ويرجع
للتاريخ، ويضيف context بعدين، من غير ما يضيّع الـ original record.»

**تسلسل العرض والوقت المقترح:**

1. تسجيل الدخول باستخدام الـ prepared synthetic caregiver --- 0:30.
2. اختيار الـ prepared recipient --- 0:30.
3. إنشاء note قصيرة بملاحظات synthetic --- 1:00.
4. الحفظ واسترجاع الـ note من recipient history --- 0:45.
5. إضافة correction --- 0:45.
6. فتح التسجيل الأصلي مرة تانية وإظهار correction event بشكل منفصل ---
   0:45.

تجنبوا أي external AI-provider calls. جهّزوا الـ session والـ recipient
والـ browser قبل بداية العرض. لو الـ live environment حصل فيه عطل، ما
تدّعوش إن العملية نجحت، وما تعرضوش أي secrets؛ اشرحوا المشكلة واستخدموا
الـ prepared synthetic screenshots علشان تكملوا الشرح.

------------------------------------------------------------------------

## ACT VIII --- علاء شحاتة: الختام (السلايد 20)

### [SLIDE 20 --- الختام · 0:30]

**علاء:** «الرعاية ما ينفعش تفاصيلها تضيع وقت تسليم المسؤولية من شخص
للتاني. Rafeek بيساعد إن الملاحظات اليومية تفضل واضحة، والتصحيحات قابلة
للتتبع، وفريق الرعاية يقدر يرجع لنفس السجل المشترك.

شكرًا لمشرفنا مينا يونان، ولشريك التدريب GlobalKnowledge، ولكل شخص دعم
المشروع. وشكر كبير لزمايلي إبراهيم ومحمد ومحمود على شغلهم في الـ backend
والـ security والـ database والـ testing وتجربة مقدم الرعاية.

شكرًا ليكم، وإحنا جاهزين نجاوب على أسئلتكم.»

**خدوا لحظة، بصّوا للحضور، وسيبوا سلايد الختام ظاهرة.**

------------------------------------------------------------------------

## Checklist نهائي قبل العرض

- الوقت المستهدف **30:00 بالضبط**، شامل الـ live demonstrations
  والانتقالات بين المتحدثين. فقرة الأسئلة تكون بعد انتهاء وقت العرض،
  إلا لو المنظم طلب غير كده.
- علاء مسؤول عن السلايدات 1--8، وسلايد نتائج الجودة 13، وعرض Postman
  في السلايد 16، والـ web demo في السلايد 19، والختام.
- إبراهيم مسؤول عن الـ class diagram وشرح `DailyNoteService`، وبعدها
  يرجع لعرض اختبار medication-intake repository.
- محمد مسؤول عن شرح قاعدة البيانات والـ ERD، وبعدها عرض JUnit الخاص
  بالـ business logic.
- محمود مسؤول عن عرض Selenium وملف الـ defects PDF الرسمي.
- اذكروا تعاون الفريق على GitHub في السلايد 2: الـ branches والـ Pull
  Requests والـ Issues والـ reviews ساعدت الفريق يفضل متابع ومتفق على
  نفس التغييرات.
- اشرحوا الـ 700 test باعتبارها accumulated backend JUnit regression
  suite، واربطوا الـ test-first practice باللي اتعلمتوه في DEPI
  initiative classes. ما تحسبوش أمثلة الـ logic والـ integration اللي
  هتعرضوها كأرقام إضافية فوق الـ 700.
- آخر أرقام JaCoCo هي: 93.2% line، و92.5% instruction، و76.5% branch،
  و93.8% method، و99.5% class coverage.
- آخر Postman CI job مخصص نجح في 95 request و95 script و129 assertion.
  دي نتيجة CI، مش نتيجة الـ live desktop run.
- رقم Selenium، وهو 216 execution، يخص revision أقدم ومحدد، مش الـ
  current presentation branch.
- استخدموا Postman Desktop Collection Runner في العرض، ووضّحوا الفرق
  بينه وبين Newman المستخدم في الـ CI.
- استخدموا synthetic data فقط. ممنوع عرض بيانات حقيقية لمتلقي الرعاية
  أو passwords أو tokens أو provider keys.
- ما توصفوش الـ deterministic safety cues على إنها تشخيص طبي أو
  thresholds معتمدة إكلينيكيًا.
- DEF-004 مشكلة تاريخية تم إصلاحها. اعرضوا الـ PDF، وما تحاولوش تعيدوا
  إظهار الـ HTTP 500 القديم بشكل متعمد.
