# رفيق --- سكريبت عرض DEPI (النسخة 2)

**مسار Software Testing · مشروع التخرج · ٤ متحدثين · حوالي ٢٦ دقيقة + أسئلة**

## توزيع الأدوار والوقت

| المتحدث | السلايدات | الوقت |
|---|---|---|
| علاء | 1 · 2 (افتتاح) · 3 · 7 · 8 · 13 · 18 · 20 | 6:50 |
| إبراهيم | 2 · 6 · 9 · 10 · 15 | 5:45 |
| محمد | 2 · 11 · 12 · 14 · 16 | 5:10 |
| محمود | 2 · 4 · 5 · 17 · 19 | 7:50 |
| **الإجمالي** | | **25:35** |

الفرق بين 25:35 والـ 30 دقيقة هو **buffer** للانتقالات بين المتحدثين (حوالي 14 انتقال) وأي تأخير في الـ live runs. ما تستهلكوش الـ buffer ده في الكلام.

## قواعد الـ live runs (مهم)

- **كل اختبار اتشغّل قبل العرض.** الـ terminal أو الـ Runner يكون مفتوح وعليه نتيجة ناجحة جاهزة. لو الوقت ضيق أو حصل تأخير، اعرضوا النتيجة الجاهزة بدل ما تستنوا Maven أو المتصفح.
- الـ IDE يكون مفتوح على الملف، والـ font متكبّر (150% تقريبًا)، والـ cursor واقف على أول نقطة هتشرحوها.
- **ما تقروش الكود بصوت عالي.** أشّروا على السطر وقولوا إيه اللي بيضمنه.
- لو أي live run فشل: ما تدّعوش إنه نجح. اشرحوا بهدوء واعرضوا النتيجة الجاهزة.

------------------------------------------------------------------------

## الافتتاح

### [SLIDE 1 --- الغلاف · علاء · 0:30]

**علاء:** «صباح الخير. إحنا فريق رفيق --- Rafeek --- ومشروعنا platform ثنائي اللغة، عربي وإنجليزي، لتوثيق الرعاية اليومية ومتابعتها. وده مشروع التخرج بتاعنا في DEPI، مسار Software Testing.

"رفيق" معناها الصاحب اللي بيسندك. والفكرة إن مقدم الرعاية يلاقي ملاحظات اليوم كلها في مكان واحد، وإن المعلومة المهمة ما تضيعش وقت تسليم الحالة لشخص تاني.»

### [SLIDE 2 --- الفريق · الأربعة · 1:05]

**علاء:** «أنا علاء شحاتة، قائد المشروع. هعرّفكم على الفريق، وكل واحد هيقول اشتغل على إيه.»

**إبراهيم:** «أنا إبراهيم. اشتغلت على الـ backend بتاع الـ daily notes، والـ validation، والـ history.»

**محمود:** «أنا محمود. اشتغلت على تجربة مقدم الرعاية في الـ web app بـ React وTypeScript، وعلى الـ accessibility ودعم الـ RTL.»

**محمد:** «أنا محمد. اشتغلت على الـ authentication والـ security والـ care plans والـ audit logging.»

**علاء:** «المشروع تحت إشراف مينا يونان، وبشراكة التدريب مع GlobalKnowledge، وكود مجموعتنا في DEPI هو ONL5_SWD6_S2. واشتغلنا كلنا على GitHub: كل واحد على branch منفصل، وPull Requests، وreview قبل أي دمج، فكل تغيير كان واضح وممكن نرجعله.»

### [SLIDE 3 --- المشكلة · علاء · 0:45]

**علاء:** «تخيّلوا مقدمة رعاية خلّصت الوردية بالليل، وجاية مقدمة تانية الصبح. الأولى كانت لاحظت حاجة مهمة عن المريض، بس الملاحظة دي كانت في ورقة، أو رسالة، أو في دماغها. الصبح الحاجة دي مش واصلة.

ولو حد عدّل ملاحظة ومحدش عارف إيه اللي اتغير، بيبقى صعب نرجع للتاريخ ونفهم اللي حصل.

إحنا مش بنقول إن عندنا إحصائية بتقيس حجم المشكلة؛ إحنا بنوصف تحدي توثيق حقيقي، وده اللي رفيق معمول علشانه.»

### [SLIDE 4 --- الحل · محمود · 0:45]

**محمود:** «رفيق مبني على workflow بسيط بيتكرر كل يوم. مقدم الرعاية بيسجل الملاحظات في fields منظمة، ومعاها وصفه هو للموقف. التسجيل الأصلي بيفضل محفوظ زي ما هو، وأي تصحيح بيتضاف لوحده وبيبقى ليه trace واضح.

بعد كده يقدر يرجع لتاريخ الشخص ويشوف الملاحظات والتصحيحات اللي عليها. والهدف إن تسليم المسؤولية يبقى أوضح، ومقدم الرعاية يفضل هو المتحكم في اللي بيسجله.»

### [SLIDE 5 --- الإمكانيات · محمود · 0:50]

**محمود:** «الـ workflow ده مدعوم بست إمكانيات: تسجيل أهم ملاحظات اليوم، والكتابة بالعربي أو بالإنجليزي، وبحث في timeline خاص بكل recipient، وتصحيح بيسيب الأصل زي ما هو، وتتبع الأدوية وأحداث تناولها، وقواعد safety في الـ backend بتطلع تنبيهات يراجعها مقدم الرعاية.

والتنبيهات دي مش تشخيص طبي، ومش بديل عن رأي المختص.

وفيه كمان ميزة اختيارية للـ AI summaries والـ care plans بمفتاح المستخدم نفسه --- BYOK --- والقرار الأخير دايمًا لمقدم الرعاية: يقبل أو يعدّل أو يتجاهل. مش هنستخدمها في العرض النهارده، لأن تركيزنا على الاختبار.»

### [SLIDE 6 --- التكنولوجيا · إبراهيم · 0:45]

**إبراهيم:** «الـ backend معمول بـ Java 21 وSpring Boot 3.3.4. استخدمنا Spring Security وJWT للـ authentication، وSpring Data JPA وHibernate للـ persistence، وPostgreSQL للتخزين، وFlyway لإدارة الـ schema migrations. وMaven للـ build، وJUnit 5 للاختبارات، وJaCoCo لقياس الـ coverage.

الـ web client بـ React وTypeScript وبيكلّم الـ backend عن طريق REST API. وتطبيق Android بـ Kotlin وJetpack Compose، وبيستخدم Room كـ local-first database مستقلة.

وهنركّز في الباقي على الـ Java backend، لأنه اللي بيربط الـ business logic بالـ database وبالاختبارات.»

------------------------------------------------------------------------

## المعمارية واستراتيجية الاختبار

### [SLIDE 7 --- المعمارية · علاء · 0:50]

**علاء:** «قبل ما ندخل في تفاصيل، خلّونا نفهم كل جزء موجود فين. الـ connected web application ماشية في مسار واضح: الـ React وTypeScript client بيبعت request للـ REST API؛ والـ Spring Boot backend بيتأكد من هوية مقدم الرعاية، ويعمل validation، ويطبّق قواعد الـ ownership والـ business logic، وبعدها يقرأ أو يكتب في PostgreSQL.

أما تطبيق Android فهو تطبيق منفصل، local-first، وبيستخدم Room؛ مش client تاني على نفس الـ backend. فخلّوا المسار ده في بالكم: React ← REST ← Spring Boot ← PostgreSQL.»

### [SLIDE 8 --- استراتيجية الاختبار · علاء · 1:10]

**علاء:** «بدأنا الاختبار بسؤال بسيط: إيه اللي مينفعش يحصل غلط؟ مينفعش مقدم رعاية يشوف بيانات مقدم رعاية تاني. والـ retry مينفعش يعمل duplicate. وأي correction ما يمسحش الأصل من غير trace. وأي تغيير في الـ repository ما يبوّظش الـ persistence. والـ browser workflow لازم يفضل شغال بالعربي والإنجليزي وعلى أحجام شاشات مختلفة.

ومن هنا قسمنا الاختبار لثلاث طبقات بتكمّل بعض: JUnit للـ business rules والـ persistence، وPostman للـ HTTP contract الفعلي --- الـ authentication والـ validation والـ ownership --- وSelenium لتجربة المستخدم في الـ browser.

ما اخترناش tools الأول وبعدين دوّرنا على حاجة نختبرها؛ بدأنا بالمخاطر، وبعدها اخترنا الطبقة اللي تثبت كل requirement.

هسلّم لإبراهيم، هيوريكم إزاي تصميم الـ Java بيفصل المسؤوليات دي.»

------------------------------------------------------------------------

## تصميم وتنفيذ Java

### [SLIDE 9 --- Class diagram · إبراهيم · 1:15]

**إبراهيم:** «شكرًا يا علاء. الـ diagram ده بيوضح رحلة request إنشاء daily note جوه الـ Java application.

في أول المسار NoteController بيستقبل الـ REST request ويسلّمه لـ DailyNoteService، وهي اللي بتنسّق الـ business rules. الـ service بتتعامل مع DailyNoteRepository، وده interface، فالـ service مش محتاجة تعرف تفاصيل الـ SQL.

الـ DailyNote مرتبطة بالـ caregiver والـ care recipient، وبترث الـ observation fields المشتركة من ObservationColumns. وبعد الـ write الناجح الـ service بتسجّل audit event في نفس الـ transaction.

ده تطبيق عملي لـ encapsulation وinheritance وabstraction. والـ diagram مبسّط عن قصد علشان نتابع المسار المهم.»

### [SLIDE 10 --- DailyNoteService في الـ IDE · إبراهيم · 2:00]

**إبراهيم --- اخرج من العرض وافتح الـ IDE على:**

`backend/src/main/java/com/caregiver/notes/DailyNoteService.java`

**الأسلوب:** أشّر على كل نقطة بالـ cursor وقول جملة أو اتنين. **ما تقراش الكود.**

**إبراهيم:**

1. **الـ owner.** «`create()` بتجيب الـ caregiver ID من الـ authenticated context، مش من الـ request body. يعني الـ client مش بيحدد مين صاحب السجل. دي security boundary مهمة.»
2. **الـ idempotency.** «بنعمل normalization للـ idempotency key ونشوف لو الـ request اتنفّذ قبل كده. نفس الـ key ونفس الـ payload بيرجّع نفس النتيجة، ونفس الـ key مع payload مختلف بيترفض كـ conflict.»
3. **الـ ownership والـ audit.** «بنتأكد إن الـ recipient تابع للـ caregiver وإنه active، وبعدها بنحفظ الـ note ونسجّل الـ audit event في نفس الـ transaction. الاتنين ينجحوا مع بعض أو يفشلوا مع بعض.»
4. **`recoverCreate()`.** «لو requestين متطابقين وصلوا في نفس اللحظة، الـ unique constraint في الـ database هي اللي بتحسم مين ينجح. اللي خسر بيعمل fresh read: payload مطابق يرجّع النتيجة، ومختلف يرجّع conflict.»
5. **`append()`.** «بتضيف addendum منفصل ومش بتعمل overwrite للأصل. ده الـ correction path اللي نقدر نتتبعه.»

**إبراهيم:** «الخلاصة: الـ class دي بتجمع identity والـ validation والـ ownership والـ safe retries والـ audit، علشان كده بنختبرها على أكتر من مستوى.»

**[ارجعوا للعرض.]**

------------------------------------------------------------------------

## قاعدة البيانات

### [SLIDE 11 --- نظرة عامة · محمد · 0:40]

**محمد:** «هشرح قاعدة البيانات من زاوية الـ ownership وسلامة البيانات. استخدمنا PostgreSQL للـ connected web application، وSpring Data JPA وHibernate بيعملوا mapping بين الـ Java entities والجداول، وFlyway بيدير الـ versioned migrations علشان تغييرات الـ schema تتطبق بشكل منظم ومتكرر.

والـ foreign keys والـ uniqueness constraints والـ transactions بتحمي العلاقات وتمنع الـ inconsistent writes. الـ schema الكامل فيه 12 table، والسلايد الجاي بيركّز على 9 أساسيين علشان العلاقات تبقى واضحة.»

### [SLIDE 12 --- ERD · محمد · 1:00]

**محمد:** «نبدأ من الـ caregiver: كل caregiver مسؤول عن care recipients، وكل recipient عنده daily notes وcare-plan versions وسجلات أدوية.

الـ daily note هي التسجيل الأصلي في تاريخ معين. وأي تغيير بعد كده بيتمثل بشكل منفصل: addenda وcorrection batches وevents. علشان التصحيح يبقى traceable.

وmedication intake events مرتبطة بالـ medication والـ recipient، والـ audit events بتسجّل العمليات المهمة. الـ ERD بيوضح 9 tables أساسية، مش كل الـ 12.»

------------------------------------------------------------------------

## أدلة الجودة

### [SLIDE 13 --- النتائج والـ coverage · علاء · 1:15]

**علاء:** «دلوقتي الأدلة. الـ backend JUnit regression suite وصلت لـ 700 test ناجحين من غير failures أو errors. والرقم ده suite متراكمة، مش 700 زيادة على الأمثلة اللي هنشوفها.

JaCoCo سجّل 93.2% line coverage، و92.5% instruction، و76.5% branch، و93.8% method، و99.5% class.

وبالنسبة لأسلوب الشغل: اتعلمنا test-first من حصص DEPI وطبّقناه في أجزاء من المشروع --- نحدد السلوك المتوقع، نكتب test يثبته، وبعدها ننفّذ. مش معنى كده إن كل test اتكتب قبل الـ implementation، لكن الـ regression suite ساعدتنا نحافظ على السلوك مع كل تعديل.

وهنشوف دلوقتي مثالين: business logic test، وdatabase integration test.»

> **تنبيه:** السلايد فيها رقم Postman قديم. **ما تقروهوش بصوت عالي** لحد ما يتحدّث.

------------------------------------------------------------------------

## العروض العملية

### [SLIDE 14 --- JUnit business logic · محمد · 1:15]

**محمد --- اخرج من العرض.** الـ terminal عليه النتيجة جاهزة:

`mvn -f backend/pom.xml -Dtest=SafetySignalEvaluatorTest test`

**محمد:** «ده unit test للـ SafetySignalEvaluator. الفكرة إننا بنفصل الـ business logic عن أي database أو service خارجي، ونختبر الـ deterministic rules مباشرة.

الاختبار بيغطي مجموعات مختلفة من الـ observations، والـ boundary cases، والـ missing values --- وإن القيمة الناقصة ما تتحوّلش لاستنتاج مش موجود في البيانات.

الـ evaluator ممكن يطلّع safety cue يساعد مقدم الرعاية يراجع الملاحظة، لكنه مش medical diagnosis. ولاحظوا إن الاختبار ده مش بيلمس Spring ولا PostgreSQL؛ هو مركّز على صحة الـ decision logic.»

**[اعرضوا النتيجة الناجحة وارجعوا للعرض.]**

### [SLIDE 15 --- JUnit database integration · إبراهيم · 1:30]

**إبراهيم --- اخرج من العرض.**

`mvn -f backend/pom.xml -Dtest=MedicationIntakeEventRepositoryTest test`

**إبراهيم:** «المثال اللي فات اختبر المنطق من غير database. هنا بنختبر إن الـ persistence بتحفظ وترجّع البيانات صح.

الاختبار بيشغّل Spring JPA test context، وبيطبّق Flyway migrations على H2 في PostgreSQL compatibility mode، وده database معزولة للاختبار. بينشئ caregiver وrecipient وmedication، ويحفظ intake event، ويعمل flush، ويمسح الـ persistence context، وبعدين يحمّل الـ event من الصفر.

بعدها بيتأكد إن الـ references والـ intake state والـ verification state والـ timestamps رجعوا صح. وفيه حالات بتتأكد إن TAKEN وMISSED وUNSURE بيفضلوا مختلفين، وإن الـ verification state بتتخزّن لوحدها عن حالة الدواء المُبلَّغ عنها.

ده دليل إن الـ mapping والـ repository شغالين بعد دورة حفظ واسترجاع فعلية. والـ database دي للاختبار بس، مش الخاصة بالـ live demo.»

**[اعرضوا النتيجة وارجعوا للعرض.]**

### [SLIDE 16 --- Postman · محمد · 2:00]

**محمد --- اخرج من العرض وافتح Postman Desktop Collection Runner.** يكون عملتوا run كامل قبل العرض.

**محمد:** «دلوقتي بنطلع مستوى ونختبر الـ HTTP API من حدودها الفعلية: بنبعت requests حقيقية، مش بننادي Java methods.

الـ collection فيها 95 request في 8 folders، بتغطي الـ authentication والـ recipients والـ daily notes والـ medications والـ safety signals والـ care plans والـ security tests. بنشغّلها بالترتيب المتوثّق لأنها بتنشئ وبتعيد استخدام tokens وresource IDs.

نقطة مهمة: نجاح الـ API test مش معناه دايمًا 200. لو request من غير authentication رجع 401 يبقى ده الصح. والوصول لبيانات مش بتاعتك ممكن يرجع 404 بشكل صحيح. والـ conflict أو الـ invalid payload ممكن يرجعوا 409 أو 422. الاختبار ناجح لما الـ actual response يطابق الـ API contract المتوقع.

وركّزوا على اختبارات الـ caregiver isolation: مقدم رعاية تاني، ببيانات synthetic، المفروض ما يقدرش يقرأ أو يعدّل سجلات الأول.

كله على disposable database وبيانات synthetic بس. وفي الـ CI بنشغّل نفس الـ collection headless بـ Newman؛ لكن العرض هنا من Collection Runner.»

**[اعرضوا الـ run summary الجاهز، وبعدها ارجعوا للعرض.]**

> **قبل ما تقولوا أي أرقام للـ CI أو الـ assertions:** اتأكدوا من run أخضر فعلي في GitHub Actions، وحدّثوا السلايد 13 بنفس الأرقام. لحد دلوقتي أرقام الـ Postman مش متحقق منها، فاعرضوا بس اللي ظاهر في الـ Runner.

### [SLIDE 17 --- Selenium · محمود · 2:00]

**محمود --- اخرج من العرض.** من المسار `docs/testing/selenium`، والنتيجة الجاهزة مفتوحة.

**محمود:** «استخدمنا Selenium علشان نختبر تجربة الـ browser زي ما المستخدم بيشوفها. عندنا Java Selenium suite فيها 27 scenario، بتشتغل بالعربي والإنجليزي وعلى 4 أحجام شاشة: 1280 و768 و390 و320 pixel. يعني 8 profiles مختلفة.

نتيجة الـ 216 ناجحة اتسجّلت على نسخة أقدم ومحددة من التطبيق، ومش بنقدمها كتشغيل على الـ branch الحالي.

الـ live demo هو سيناريو MT-14: فقدان تأكيد العملية وبعدها إعادة المحاولة. ركّزوا إزاي الـ browser بيتعامل مع الـ retry من غير ما ينفّذ نفس الإجراء مرتين بالغلط.»

**Windows PowerShell:**

```powershell
.\mvnw.cmd "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
```

**Linux/macOS:**

```bash
./mvnw "-Dtest=NotesTest#mt14LostConfirmationAndRetry" "-Dqa.profiles=ar-320" "-Dqa.demo=true" test
```

**[اعرضوا حركة الـ browser أو الـ run الجاهز ونتيجة Surefire، وارجعوا للعرض.]**

### [SLIDE 18 --- سجل العيوب · علاء · 1:30]

**علاء --- افتح:** `docs/testing/rafeek-defects-report.pdf`

**علاء:** «الاختبار مش بس إننا نعرض نتائج خضراء. لازم نوثّق المشاكل بوضوح علشان أي developer يفهمها ويعيد خطوات ظهورها ويتأكد إن الإصلاح نجح.

التقرير فيه 14 finding: 12 منهم Fixed and Verified، و2 Closed مع توضيح الـ remaining limitations. وكلمة Closed مش معناها إن المشكلة اتصلحت بالكامل.

خلّونا نبص على DEF-004: typed correction على note فيها observation حالتها Not recorded كانت بترجّع HTTP 500. التقرير موثّق فيه الـ component والـ setup وخطوات الظهور والـ expected وactual behaviour والـ root cause والإصلاح وطريقة التحقق.

الإصلاح كان canonicalisation لحالات الـ null observations، واتحقق منه بـ 18 من 18 focused controller tests وبالـ backend suite كلها. ده تقرير تاريخي لمشكلة اتصلحت، ومش هنعيد إظهارها؛ الهدف إنها وطريقة حلها يفضلوا موثّقين وقابلين للتتبع.»

------------------------------------------------------------------------

## العرض الحي والختام

### [SLIDE 19 --- Live Web Demo · محمود · 4:00]

**محمود --- اخرج من العرض وافتح الـ prepared web application.** الـ session والـ recipient والـ browser يكونوا جاهزين.

**محمود:** «إحنا شفنا المعمارية والتنفيذ والاختبارات. دلوقتي نشوف التطبيق شغّال. ده الـ connected web client على نفس المسار: React ← REST API ← Spring Boot ← PostgreSQL. هستخدم caregiver وrecipient ببيانات synthetic.»

| # | الخطوة | الوقت |
|---|---|---|
| 1 | تسجيل الدخول بالـ synthetic caregiver | 0:30 |
| 2 | اختيار الـ recipient | 0:20 |
| 3 | إنشاء daily note قصيرة | 0:50 |
| 4 | الحفظ واسترجاع الـ note من الـ history | 0:40 |
| 5 | إضافة correction | 0:50 |
| 6 | فتح الأصل وإظهار الـ correction لوحدها | 0:50 |

**محمود (عند الخطوة 6):** «لاحظوا: الـ original note لسه موجودة زي ما هي، والـ correction ظاهرة لوحدها وليها history. إحنا مش بنعمل overwrite يخفي اللي كان مكتوب. وده جوهر رفيق: مقدم الرعاية يسجّل ويرجع للتاريخ ويضيف context بعدين من غير ما يضيّع الأصل.»

**تنبيهات:** من غير أي external AI-provider calls. ما تعرضوش secrets أو بيانات حقيقية. لو الـ environment وقع، ما تدّعوش إن العملية نجحت؛ اشرحوا واستخدموا الـ synthetic screenshots الجاهزة.

### [SLIDE 20 --- الختام · علاء · 0:30]

**علاء:** «تفاصيل الرعاية ما ينفعش تضيع وقت تسليم المسؤولية. رفيق بيساعد إن الملاحظات اليومية تفضل واضحة، والتصحيحات تتتبّع، والفريق يرجع لنفس السجل.

شكرًا لمشرفنا مينا يونان، ولـ GlobalKnowledge، ولكل حد دعم المشروع. وشكرًا لزمايلي إبراهيم ومحمد ومحمود. شكرًا ليكم، وإحنا جاهزين لأسئلتكم.»

**خدوا لحظة، بصّوا للحضور، وسيبوا سلايد الختام ظاهرة.**

------------------------------------------------------------------------

## Q&A --- أسئلة متوقعة وإجابات قصيرة

**ليه ما اتكلمتوش كتير عن الـ AI؟** «مسارنا Software Testing، فركّزنا على الجودة. الـ AI اختياري بمفتاح المستخدم، والقرار الأخير دايمًا لمقدم الرعاية، والـ safety rules في الـ backend deterministic ومختبرة.»

**تطبيق Android متصل بالـ backend؟** «لأ، هو local-first بـ Room، ومستقل عن الـ Spring backend.»

**الـ safety cues دقيقة طبيًا؟** «لأ، هي deterministic rules بتساعد المراجعة، مش تشخيص ولا thresholds معتمدة إكلينيكيًا.»

**ليه الـ branch coverage 76.5% وهي أقل رقم؟** «branch coverage مقياس أصعب، ومش بنخبّي إنه الأقل. ركّزنا على المسارات الحرجة --- ownership والـ retries والـ corrections --- وبنعتبره مجال تحسين.»

**الـ 216 Selenium على أنهي نسخة؟** «على نسخة أقدم ومحددة، مش على الـ branch الحالي، وبنقدّمها كده.»

**الـ 700 test فيها الأمثلة؟** «أيوه، suite متراكمة، والأمثلة جزء منها.»

**إيه الفرق بين JUnit وPostman وSelenium؟** «JUnit للـ logic والـ persistence، وPostman للـ HTTP contract الفعلي، وSelenium لتجربة المستخدم في الـ browser.»

**يعني إيه Closed في الـ defects؟** «يعني اتقفل مع توضيح limitation متبقّية، مش إن المشكلة اتصلحت بالكامل.»

**استخدمتوا بيانات حقيقية؟** «لأ، synthetic بس.»

------------------------------------------------------------------------

## Checklist قبل العرض

- **حدّثوا سلايد 13** (رقم Postman القديم) بعد ما تتأكدوا من run أخضر فعلي، أو ما تقروش الرقم.
- جرّبوا كل الـ live runs مرة كاملة بالتوقيت، وجهّزوا النتائج الجاهزة.
- أرقام الـ JaCoCo الحالية: 93.2% line · 92.5% instruction · 76.5% branch · 93.8% method · 99.5% class.
- الـ 700 test suite متراكمة، والأمثلة جزء منها، مش زيادة عليها.
- رقم Selenium (216) يخص نسخة أقدم ومحددة، مش الـ branch الحالي.
- أرقام زي 12 tables و14 findings و18 controller tests اتنقلت من السكريبت القديم ولسه محتاجة مراجعة سريعة قصاد الـ repo.
- بيانات synthetic بس. ممنوع passwords أو tokens أو provider keys على الشاشة.
- DEF-004 مشكلة تاريخية؛ ما تعيدوش إظهارها.
