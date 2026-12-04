# إحصائي (Ihsai)

برنامج إحصاء **مجاني ومفتوح المصدر** بواجهة **عربية كاملة** (من اليمين إلى اليسار)، فكرته وطريقة عمله قريبتان من SPSS (قوائم، عرض البيانات وعرض المتغيرات، نافذة نتائج، نافذة أوامر Syntax)، ومعه أفكار حديثة. الكود مكتوب من الصفر (ترخيص MIT)، بدون نسخ من برامج أخرى. [English below](#english)

![عرض البيانات](docs/ihsai-screenshot-1-data.png)
![تقرير الانحدار مع التفسير بالعربية](docs/ihsai-screenshot-2-regression-report.png)
![رسم بياني وانحدار لوجستي](docs/ihsai-screenshot-3-chart-logistic.png)
![العرض على الهاتف](docs/ihsai-screenshot-4-mobile-menu.png)

## التحميل
من صفحة [Releases](../../releases):
- `Ihsai-<الإصدار>-win10-11-x64.exe` لويندوز 10 و11.
- `Ihsai-<الإصدار>-win7-x64.exe` لويندوز 7 (SP1) و8 (Electron 22، Chromium 108).
- يمكن أيضا فتح الملف `src/index.html` مباشرة في أي متصفح حديث بدون تثبيت (وعلى الهاتف).
- الملفات غير موقّعة رقميا، فقد يعرض ويندوز تحذير SmartScreen: اضغط «مزيد من المعلومات» ثم «تشغيل على أي حال».

## المميزات
- **الملفات:** فتح وحفظ SPSS (`.sav` و`.zsav`) بتسميات المتغيرات والقيم والقيم المفقودة؛ استيراد Excel (`.xlsx`) وCSV (يتعرف على الفاصلة المنقوطة والفاصلة العشرية والأرقام العربية-الهندية)؛ سحب وإفلات الملفات؛ تصدير النتائج HTML وWord وبنمط APA.
- **البيانات:** جدول قابل للتعديل واللصق من Excel، عرض المتغيرات، ترتيب، اختيار حالات، تقسيم الملف، أوزان، حساب متغير (Compute)، إعادة ترميز، ترتيب الرتب، تجميع (Aggregate)، تحويل الأعمدة والصفوف، دمج ملفات، قيم Z، تصنيف في فئات، استبدال القيم المفقودة، تحليل الفقد، تراجع (Ctrl+Z).
- **الوصفي:** إحصاء وصفي، تكرارات، Explore، جداول تقاطعية، فحص الافتراضات بنقرة واحدة.
- **المقارنات:** اختبارات T، ANOVA مع مقارنات بعدية، GLM (النوع III)، قياسات متكررة، MANOVA (مع متغيرات مصاحبة)، نموذج مختلط (تقاطع وميل عشوائيان).
- **اللامعلمية والفئوية:** مان-ويتني، كروسكال-واليس، ويلكوكسون، الإشارة، فريدمان، ماكنمار، ذو الحدين، كاي تربيع، كولموجروف-سميرنوف، كوكران Q، كندال W، جونكهير-تيربسترا، اختبار التتابع، مانتل-هنزل وBreslow-Day، كابا، ICC، اختبار التبديل، Bootstrap.
- **الانحدار:** خطي، لوجستي (ثنائي ومتعدد وترتيبي)، ROC، نماذج خطية معمَّمة (بواسون، ذو الحدين السالب، غاما)، البقاء (Kaplan-Meier وCox)، شجرة قرار CART.
- **متعدد المتغيرات:** تحليل عاملي وPCA، تمييزي، K-Means، عناقيد هرمية، MDS، ألفا كرونباخ.
- **السلاسل الزمنية:** ACF/PACF وAR وARIMA مع تنبؤ.
- **الرسوم:** مدرج، صندوقي، انتشار، أعمدة، متوسطات مع فاصل ثقة، دائري، خطي، مصفوفة انتشار؛ تحرير الرسم بالنقر المزدوج (أو النقر على الهاتف).
- **أفكار حديثة:** تفسير تلقائي للنتائج بالعربية (يمكن إيقافه)، بحث سريع عن أي أمر (Ctrl+K)، وضع داكن، حفظ تلقائي للجلسة، واجهة تعمل على الهاتف واللوحي، نافذة أوامر Syntax بأوامر شبيهة بـ SPSS.

## حدود معروفة (بصراحة)
- لم يُقارَن البرنامج بنسخة SPSS الأصلية. الاختبارات الآلية (أكثر من 370 فحصا) تقارن النتائج بمكتبات Python المعروفة (statsmodels وscipy وscikit-learn وpingouin) وبقراءة ReadStat لملفات SAV، وأي فرق عن SPSS في اصطلاحات معينة مذكور هنا.
- ملفات exe لم تُجرَّب على ويندوز حقيقي (بُنيت عبر GitHub Actions فقط)، ولم تُجرَّب نسخة الهاتف في تطبيق APK حقيقي. تأكد من أن الملف يعمل عندك قبل الاعتماد عليه.
- اصطلاحات SPSS: اختبار Brown-Forsythe يستعمل درجات حرية SPSS؛ p لاختبار Lilliefors تقريبي.
- النموذج المختلط يستعمل اختبارات z؛ Cox بطريقة Breslow فقط وبدون متغيرات متغيرة مع الزمن؛ MDS الكلاسيكي وليس ALSCAL؛ النماذج المعمَّمة بارتباط لوغاريتمي فقط؛ شجرة القرار بدون تقليم أو تحقق متقاطع.
- Jonckheere-Terpstra وBootstrap واختبار التبديل: p تقريبية أو تعتمد على البذرة العشوائية (تظهر البذرة في النتيجة).
- غير مدعوم: CFA وSEM والإحلال المتعدد وملفات `.spv`، وملفات xls القديمة وpor، ومجموعات الإجابات المتعددة. نافذة Syntax تدعم مجموعة جزئية من أوامر SPSS.
- عرض بيانات كبيرة جدا (أكثر من 50 ألف صف) بطيء؛ التحليل العنقودي الهرمي حتى 400 حالة؛ التراجع لا يشمل التعديل في عرض المتغيرات ولا يُحفظ للجداول الكبيرة.
- على الهاتف: الحفظ يحتاج أن يعرّف تطبيق APK الدالة `window.ihsaiSave(bytes, name, type)`، وجدول البيانات أسهل بلوحة مفاتيح.

## البناء والاختبار
`npm install` ثم `npm run dist` (ويندوز). ملف `.github/workflows/release.yml` يبني النسختين (Win10/11 وWin7) وينشر إصدارا عند دفع وسم مثل `v0.10.1`. نسخة Win7 تستعمل `package.win7.json`. الكود كله في `src/index.html`. الاختبارات في `tests/` (انظر `tests/README.md`)، وتحتاج Python مع pandas وstatsmodels وscipy وChrome.

## الترخيص
MIT، انظر [LICENSE](LICENSE).

---

## English

**Ihsai** is a free, open-source (MIT) statistics program with a full Arabic right-to-left interface. Its workflow is close to SPSS (menus, Data View and Variable View, output viewer, Syntax window) with modern ideas added. The code is written from scratch, with nothing copied from other programs. The screenshots above show the Arabic UI: Data View, a regression report with the automatic Arabic interpretation, a chart with logistic fit, and the phone layout.

### Download
From the [Releases](../../releases) page:
- `Ihsai-<version>-win10-11-x64.exe` for Windows 10 and 11.
- `Ihsai-<version>-win7-x64.exe` for Windows 7 (SP1) and 8 (Electron 22, Chromium 108).
- You can also open `src/index.html` directly in any modern browser without installing anything (including on a phone).
- The exes are not code-signed, so Windows may show a SmartScreen warning: click "More info" then "Run anyway".

### Features
- **Files:** open and save SPSS files (`.sav` and `.zsav`) with variable labels, value labels and missing values; import Excel (`.xlsx`) and CSV (detects semicolon separators, decimal commas and Arabic-Indic digits); drag and drop; export results as HTML, Word and APA style.
- **Data:** editable grid with paste from Excel, Variable View, sorting, case selection, split file, weights, Compute, Recode, ranks, Aggregate, restructure (cases to variables and back), file merge, z scores, binning, missing-value replacement, missing-data analysis, undo (Ctrl+Z).
- **Descriptives:** descriptive statistics, frequencies, Explore, crosstabs, one-click assumption checks.
- **Comparisons:** t-tests, ANOVA with post-hoc tests, GLM (Type III), repeated measures, MANOVA (with covariates), mixed model (random intercept and slope).
- **Nonparametric and categorical:** Mann-Whitney, Kruskal-Wallis, Wilcoxon, sign, Friedman, McNemar, binomial, chi-square, Kolmogorov-Smirnov, Cochran Q, Kendall W, Jonckheere-Terpstra, runs test, Mantel-Haenszel and Breslow-Day, kappa, ICC, permutation test, bootstrap.
- **Regression:** linear, logistic (binary, multinomial, ordinal), ROC, generalized linear models (Poisson, negative binomial, Gamma), survival (Kaplan-Meier and Cox), CART decision tree.
- **Multivariate:** factor analysis and PCA, discriminant, K-Means, hierarchical clustering, MDS, Cronbach's alpha.
- **Time series:** ACF/PACF, AR and ARIMA with forecasting.
- **Charts:** histogram, boxplot, scatter, bars, means with confidence intervals, pie, line, scatter matrix; double-click (or tap on a phone) to edit a chart.
- **Modern ideas:** automatic interpretation of results in Arabic (can be turned off), quick command search (Ctrl+K), dark mode, session autosave, a layout that works on phones and tablets, and a Syntax window with SPSS-like commands.

### Known limits (honest)
- The program has not been compared with a real SPSS install. The automated tests (370+ checks) compare results with well-known Python libraries (statsmodels, scipy, scikit-learn, pingouin) and with ReadStat reading of SAV files; any convention differences from SPSS are listed here.
- The exe files have never been run on a real Windows machine (built only via GitHub Actions), and the phone version has not been tested inside a real APK. Check that the file works for you before relying on it.
- SPSS conventions: Brown-Forsythe uses the SPSS degrees of freedom; the Lilliefors p value is approximate.
- The mixed model uses z tests; Cox is Breslow only with no time-varying covariates; MDS is classic, not ALSCAL; generalized linear models support the log link only; the decision tree has no pruning or cross-validation.
- Jonckheere-Terpstra, bootstrap and the permutation test give approximate or seed-dependent p values (the seed is shown in the output).
- Unsupported: CFA, SEM, multiple imputation, `.spv` files, old `.xls` and `.por` files, and multiple-response sets. The Syntax window supports a subset of SPSS commands.
- Very large data grids (over 50,000 rows) are slow; hierarchical clustering is limited to 400 cases; undo does not cover edits in Variable View and is not kept for large grids.
- On phones: saving requires the APK wrapper to define `window.ihsaiSave(bytes, name, type)`, and the data grid is easier with a keyboard.

### Build and test
`npm install` then `npm run dist` (Windows). The `.github/workflows/release.yml` file builds both versions (Win10/11 and Win7) and publishes a release when a tag such as `v0.10.1` is pushed. The Win7 build uses `package.win7.json`. All the code is in `src/index.html`. The tests are in `tests/` (see `tests/README.md`) and need Python with pandas, statsmodels, scipy and Chrome.

### License
MIT, see [LICENSE](LICENSE).
