# إحصائي (Ihsai) - Free statistics program with an Arabic interface

[العربية](#العربية) | [English](#english)

## العربية

برنامج إحصاء مجاني بواجهة عربية كاملة للويندوز، فكرته قريبة من SPSS وjamovi، ومكتوب من الصفر (الكود كله من تأليفنا، بدون نسخ من برامج أخرى). نسخة تجريبية (Beta).

**التحميل:** من صفحة [Releases](../../releases) حمّل `Ihsai-...-portable.exe` وشغّله مباشرة (بدون تثبيت). الملف غير موقّع رقميا، فقد يظهر تحذير SmartScreen: اضغط «مزيد من المعلومات» ثم «تشغيل على أي حال». تجد في نفس الصفحة `index.html`: نفس البرنامج كملف واحد يفتح في Chrome أو Edge.

### المميزات
- فتح وحفظ ملفات **SPSS (.sav و .zsav)** مع تسميات المتغيرات وتسميات القيم والقيم المفقودة ومستوى القياس.
- استيراد **Excel (.xlsx)** و **CSV**.
- جدول بيانات قابل للتعديل (لصق من Excel، إضافة أسطر ومتغيرات).
- الإحصاء الوصفي، التكرارات، اختبار T (مستقل، مرتبط، عينة واحدة)، ANOVA مع مقارنات بعدية، الارتباط (بيرسون، سبيرمان)، كاي تربيع، الانحدار الخطي المتعدد، مان-ويتني، كروسكال-واليس.
- رسوم: مدرج تكراري، صندوقي، انتشار، أعمدة.
- القيم المفقودة المعرّفة في ملف SPSS تُستبعد تلقائيا من التحاليل.

### حدود معروفة (بصراحة)
- اختُبر قراءة وكتابة ملفات SAV مع مكتبة ReadStat المستقلة، ولم يُختبر داخل برنامج SPSS الأصلي. إذا ظهر خطأ مع ملفك افتح Issue وأرفق الملف إن أمكن.
- غير مدعوم: ملفات xls القديمة و por، تطبيق الأوزان في التحاليل، مجموعات الإجابات المتعددة. القيم المفقودة للنصوص الأطول من 8 حروف لا تُقرأ.
- نسخة exe تجريبية وغير مجرَّبة على كل إصدارات ويندوز.

## English

Free statistics program with a full Arabic (right-to-left) interface for Windows. The idea is similar to SPSS and jamovi, but all code is written from scratch (no code copied from other programs). Beta.

**Download:** get `Ihsai-...-portable.exe` from [Releases](../../releases) and run it (no install). The exe is not code-signed, so Windows SmartScreen may warn: click More info, then Run anyway. The release also has `index.html`, the same program as one file that opens in Chrome or Edge.

### Features
- Open and save **SPSS (.sav, .zsav)** files with variable labels, value labels, user-missing values and measure level.
- Import **Excel (.xlsx)** and **CSV**.
- Editable data grid (paste from Excel, add rows and variables).
- Descriptives, frequencies, t-tests (independent with Welch + Levene, paired, one-sample), one-way ANOVA with Bonferroni post-hoc, Pearson/Spearman correlation, chi-square, multiple linear regression, Mann-Whitney U, Kruskal-Wallis.
- Charts: histogram, box plot, scatter with regression line, bar chart.
- User-missing values defined in the SPSS file are excluded from all analyses.

### Known limits (honest)
- SAV read/write was tested against the independent ReadStat library, not against SPSS itself. If a file fails, open an issue and attach the file if you can.
- Not supported: old .xls and .por files, applying weights in analyses, multiple-response sets. User-missing values on strings longer than 8 characters are ignored on read. Strings longer than 32767 bytes are truncated on save.
- The exe is a beta and not tested on every Windows version.

### Build
`npm install` then `npm run dist` (Windows). The GitHub Actions workflow in `.github/workflows/release.yml` builds the exe and publishes a release when a tag like `v0.2.0` is pushed. Tests: see `tests/README.md`.

### License
MIT, see [LICENSE](LICENSE).

## Windows versions / نسخ ويندوز
Each release has two portable exes:
- `Ihsai-<version>-win10-11-x64.exe`: current Electron (45), Windows 10 and 11.
- `Ihsai-<version>-win7-x64.exe`: Electron 22.3.27 (Chromium 108, the last line supporting Windows 7 and 8), Windows 7 SP1 and up. Limits: needs Service Pack 1; Chromium 108 gets no security patches, so the program only opens local data files and never browses the web.
Both are built from the same `src/index.html` by the workflow (matrix; the Win7 job swaps in `package.win7.json`). The code compiles for the Chrome 108 target (esbuild); the exes have not been run on real Windows by the author.
