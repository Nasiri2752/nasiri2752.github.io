/* فهرست رسانه‌ها — منبع داده‌ی صفحه‌ی رسانه، صفحه‌ی اصلی و صفحه‌ی پروژه‌ها (فارسی و انگلیسی).
   توضیحات تکمیلی اختیاری صفحه‌ی مستقل: body_fa و body_en (پاراگراف‌های HTML)
   بعد از هر تغییر: python3 site-src/build_site.py
   ویدیوی تلوبیون:  tw: "0x…"        (بخش آخر لینک telewebion.net/episode/0x…)
   ویدیوی آپارات:   aparat: "xxxx"    (بخش آخر لینک aparat.com/v/xxxx)
   با درج هر دو شناسه، آپارات داخل کارت پخش می‌شود و لینک تلوبیون زیر توضیحات می‌ماند.
   poster: نام فایل فریم انتخابی که قبل از پخش نمایش داده می‌شود
   خبر متنی:        url: "https://…"
   فیلدهای متنی: title_fa/en ، source_fa/en ، date_fa/en ، desc_fa/en ، more_url + more_fa/en (اختیاری)
   id: شناسه‌ی ثابت انگلیسی (برای آمار و لینک‌ها)؛ projects: شناسه‌ی پروژه‌های مرتبط (slug) تا کارت در صفحه‌ی آن پروژه هم بیاید
   d: تاریخ میلادی به شکل YYYY-MM-DD؛ کارت‌ها خودکار از جدیدترین به قدیمی‌ترین مرتب می‌شوند
   cta_fa/en: متن دکمه‌ی روی تصویر خبر متنی (اختیاری؛ پیش‌فرض «مطالعه‌ی خبر»)
   gallery: فهرست عکس‌های گالری (اختیاری)؛ برای هر عکس یک نسخه‌ی کوچک با پسوند -t هم لازم است
            (مثلاً g-x-1.webp و g-x-1-t.webp)
*/
window.MEDIA = [
 {
  "id": "sharif-interview",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "d": "2026-09-26",
  "url": "https://news.sharif.ir/fa/article/76256078",
  "title_fa": "از طراحی تا ساخت؛ روایت پژوهشگری که دستگاه آزمون پروتز زانو را در کشور ساخت",
  "title_en": "From Design to Fabrication: The Researcher Who Built a Knee Prosthesis Test Apparatus in Iran",
  "source_fa": "روابط عمومی دانشگاه صنعتی شریف",
  "source_en": "Sharif University of Technology Public Relations",
  "date_fa": "۴ مهر ۱۴۰۵",
  "date_en": "26 Sep 2026",
  "more_url": "https://www.sharif.ir/fa/web/news/w/%D8%A7%D8%B2-%D8%B7%D8%B1%D8%A7%D8%AD%DB%8C-%D8%AA%D8%A7-%D8%B3%D8%A7%D8%AE%D8%AA%D8%9B-%D8%B1%D9%88%D8%A7%DB%8C%D8%AA-%D9%BE%DA%98%D9%88%D9%87%D8%B4%DA%AF%D8%B1%DB%8C-%DA%A9%D9%87-%D8%AF%D8%B3%D8%AA%DA%AF%D8%A7%D9%87-%D8%A2%D8%B2%D9%85%D9%88%D9%86-%D9%BE",
  "more_fa": "نسخه‌ی وب‌سایت اصلی دانشگاه ↗",
  "more_en": "On the university’s main website ↗",
  "desc_fa": "گفت‌وگو با حسن نصیری خونساری، دانش‌آموخته‌ی کارشناسی ارشد مهندسی مکانیک دانشگاه صنعتی شریف و برگزیده‌ی جایزه‌ی البرز؛ درباره‌ی مسیر طراحی و ساخت ماشین‌آلات و سامانه‌های مکاترونیکی، از یک ایده‌ی ذهنی تا ساخت دستگاه.",
  "desc_en": "An interview with Hassan Nasiri Khonsari, MSc graduate in mechanical engineering from Sharif University of Technology and Alborz Prize laureate, on designing and building machines and mechatronic systems — from an idea to a working machine.",
  "poster": "media-sharif.jpg"
 },
 {
  "id": "sharif-alborz-honor",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "d": "2026-09-21",
  "poster": "media-honor.jpg",
  "url": "https://www.sharif.ir/fa/web/news/w/%D8%AA%D8%AC%D9%84%DB%8C%D9%84-%D8%A7%D8%B2-%D8%B3%D9%87-%D8%A8%D8%B1%DA%AF%D8%B2%DB%8C%D8%AF%D9%87-%D8%AC%D8%A7%DB%8C%D8%B2%D9%87-%D8%A7%D9%84%D8%A8%D8%B1%D8%B2-%D8%AF%D8%B1-%D8%AF%D8%A7%D9%86%D8%B4%DA%AF%D8%A7%D9%87-%D8%B5%D9%86%D8%B9%D8%AA%DB%8C-%D8%B4",
  "title_fa": "تجلیل از سه برگزیده جایزه البرز در دانشگاه صنعتی شریف",
  "title_en": "Sharif University Honors Three Alborz Prize Laureates",
  "source_fa": "دانشگاه صنعتی شریف",
  "source_en": "Sharif University of Technology",
  "date_fa": "۳۰ شهریور ۱۴۰۵",
  "date_en": "21 Sep 2026",
  "desc_fa": "حسن نصیری خونساری، دانش‌آموخته‌ی دانشگاه صنعتی شریف که در شصت‌وچهارمین دوره‌ی جایزه‌ی البرز در جمع برگزیدگان بخش فناوران و مخترعان قرار گرفت، در جلسه‌ی هیئت‌رئیسه‌ی دانشگاه تقدیر شد و لوح تقدیر و نشان نقره‌ی ضرب‌شده‌ی دانشگاه شریف به او تقدیم شد.",
  "desc_en": "Hassan Nasiri Khonsari, a Sharif University of Technology graduate named among the laureates of the 64th Alborz Prize in the Technologists & Inventors category, was honored at a meeting of the university’s board and presented with a certificate of appreciation and a silver medal minted by Sharif University."
 },
 {
  "id": "alborz-64-ceremony",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "aparat": "xdw0223",
  "poster": "media-alborz.jpg",
  "title_fa": "مراسم شصت‌وچهارمین جایزه‌ی البرز",
  "title_en": "64th Alborz Prize ceremony",
  "source_fa": "بنیاد البرز",
  "source_en": "Alborz Foundation",
  "date_fa": "۳ شهریور ۱۴۰۵",
  "date_en": "25 Aug 2026",
  "desc_fa": "نسخه‌ی کامل مراسم اهدای جوایز، از کانال بنیاد البرز؛ همراه با گفت‌وگویی کوتاه درباره‌ی تجربه‌هایی که مسیر علمی و حرفه‌ای او را ساخته‌اند، جایگاه جایزه‌ی البرز به‌عنوان جایزه‌ای مردمی و نقش واقفان در حمایت از علم و پژوهش. سالن همایش‌های بین‌المللی دانشگاه شهید بهشتی.",
  "desc_en": "The full award ceremony, from the Alborz Foundation’s channel, including a short conversation about the experiences that shaped his academic and professional path, the Alborz Prize as a publicly supported award, and the role of donors in supporting science and research. International Conference Hall, Shahid Beheshti University.",
  "d": "2026-08-25"
 },
 {
  "id": "khwarizmi-26-sorting-robots",
  "projects": [
   "postal-sorting-robots"
  ],
  "d": "2025-02-23",
  "aparat": "mymgyq5",
  "poster": "media-khwarizmi26.jpg",
  "title_fa": "ربات‌های جداساز مرسولات پستی در بیست‌وششمین جشنواره‌ی جوان خوارزمی",
  "title_en": "Postal Sorting Robots at the 26th Khwarizmi Youth Award",
  "source_fa": "سازمان پژوهش‌های علمی و صنعتی ایران",
  "source_en": "Iranian Research Organization for Science and Technology (IROST)",
  "date_fa": "۵ اسفند ۱۴۰۳",
  "date_en": "23 Feb 2025",
  "desc_fa": "ویدیویی که در مراسم بیست‌وششمین جشنواره‌ی جوان خوارزمی، با حضور رئیس‌جمهور، به نمایش درآمد؛ طرحی که رتبه‌ی دوم بخش طرح‌های کاربردی را کسب کرد. حسن نصیری خونساری، طراح مکانیک نسل‌های اول تا سوم، در آن بهبودهای نسل سوم را توضیح می‌دهد: افزایش سرعت از ۱٫۱ به ۱٫۸ متر بر ثانیه، کاهش وزن از حدود ۳۰ به ۱۰ کیلوگرم، کاهش ابعاد از ۷۰×۷۰ به ۵۵×۵۵ سانتی‌متر و ساختار دوطبقه.",
  "desc_en": "A video screened at the 26th Khwarizmi Youth Award ceremony in the presence of the President, where the project won 2nd place in the applied designs category. Hassan Nasiri Khonsari, mechanical designer of generations one to three, explains the improvements in the third generation: speed raised from 1.1 to 1.8 m/s, weight cut from about 30 to 10 kg, footprint reduced from 70×70 to 55×55 cm, and a two-level structure."
 },
 {
  "id": "elites-conference-paper",
  "projects": [],
  "d": "2024-10-02",
  "url": "https://openaccess.ir/c/bmn14/paper_114387",
  "poster": "media-bmn14.jpg",
  "title_fa": "ایران در مسیر پیشرفت؛ پیوند دانشگاه و صنعت",
  "title_en": "Iran on the Path of Progress: Linking Universities and Industry",
  "source_fa": "مقاله‌ی چهاردهمین همایش ملی نخبگان",
  "source_en": "Paper, 14th National Elites Conference",
  "date_fa": "۱۱ مهر ۱۴۰۳",
  "date_en": "2 Oct 2024",
  "cta_fa": "مطالعه‌ی مقاله ↗",
  "cta_en": "Read the paper ↗",
  "more_url": "bmn14-paper.pdf",
  "more_fa": "دانلود متن کامل مقاله (PDF) ↓",
  "more_en": "Download the full paper (PDF, Persian) ↓",
  "desc_fa": "مقاله‌ای برای چهاردهمین همایش ملی نخبگان با شعار «نخبگان، حکمرانی دانش‌بنیان»، درباره‌ی افزایش کارایی آموزش عالی کشور. پیشنهاد اصلی این است که معیار ارتقای استادان از تعداد مقاله به اثربخشی اقتصادی پروژه‌های صنعتی تغییر کند، پایان‌نامه‌های دکتری از نیازهای واقعی صنعت و با حامی مالی تعریف شوند و صنعت با مشوق‌هایی مثل معافیت مالیاتی، بخشی از نیازهایش را به دانشگاه بسپارد. به تعبیر مقاله، پژوهش وقتی ارزش دارد که به فناوری و ثروت تبدیل شود و گرهی از کار کشور باز کند؛ همان الگویی که ژاپن با فرستادن دانشجویانش برای حل مسائل مشخص کشور خودش دنبال کرد.",
  "desc_en": "A paper for the 14th National Elites Conference, themed “Elites and Knowledge-Based Governance”, on making Iran’s higher education more effective. Its main proposal: base faculty promotion on the economic impact of industrial projects rather than paper counts, define PhD theses around real, funded industry needs, and encourage industry — for example through tax exemptions — to bring its problems to universities. Research, it argues, matters when it becomes technology and wealth and solves the country’s real problems, as Japan did by sending its students abroad to work on problems its own industry needed solved.",
  "gallery": [
   "g-bmn14-1.webp",
   "g-bmn14-2.webp",
   "g-bmn14-3.webp",
   "g-bmn14-4.webp",
   "g-bmn14-5.webp"
  ]
 },
 {
  "id": "ofogh-documentary",
  "projects": [
   "postal-sorting-robots",
   "knee-prosthesis-test-rig",
   "industrial-3d-printers",
   "dual-purpose-cnc"
  ],
  "tw": "0xd5fdaa5",
  "poster": "media-ofogh-aparat.jpg",
  "title_en": "Documentary: Hassan Nasiri Khonsari",
  "source_fa": "شبکه‌ی افق، برنامه‌ی «تازه‌نفس»",
  "source_en": "Ofogh TV, “Tazeh Nafas”",
  "date_fa": "پخش: ۱۶ و ۱۷ خرداد ۱۴۰۳",
  "date_en": "Aired 5–6 Jun 2024",
  "aparat": "khga3ov",
  "title_fa": "مستند تازه نفس؛ روایت زندگی حسن نصیری خونساری | از ربات سورتر تا دستگاه تست پروتز زانو",
  "desc_fa": "مستند «تازه نفس» | این قسمت: امید",
  "body_fa": "<p>علاقه‌ام به طراحی و ساخت دستگاه‌ها از دوران نوجوانی و آشنایی با فعالیت‌های برادرم در زمینه رباتیک شکل گرفت. علاقه‌ای که در سال‌های بعد، با شرکت در مسابقات رباتیک و ورود به دانشگاه، مسیر تحصیلی و حرفه‌ای‌ام را تحت تأثیر قرار داد.</p><p>در این قسمت از مستند تازه نفس، بخشی از تجربه‌های زندگی‌ام را روایت کرده‌ام؛ از اولین تلاش‌ها برای ساخت ربات و ناکامی در مسابقات، تا تحصیل در رشته مهندسی مکانیک دانشگاه علم و صنعت ایران و ادامه تحصیل در مقطع کارشناسی ارشد دانشگاه صنعتی شریف.</p><p>در ادامه، از تجربه همکاری با استادان دانشگاه، فعالیت در کارگاه خلاقه دانشکده مهندسی مکانیک شریف و چالش‌های طراحی و ساخت دستگاه تست تقید و پایداری پروتز زانو گفته‌ام. پروژه‌ای که به کسب رتبه دوم بیست‌وچهارمین جشنواره جوان خوارزمی انجامید.</p><p>در بخش‌هایی از این مستند، تصاویری از پروژه‌های دیگری مانند ساخت پرینتر سه‌بعدی، دستگاه CNC و ربات‌های سورتر پستی برای تفکیک هوشمند مرسولات نیز به نمایش درآمده است.</p><p>بخش پایانی مستند به موضوع ادامه تحصیل در خارج از کشور، انتخاب مسیر فعالیت حرفه‌ای در ایران و ظرفیت‌های موجود برای طراحی و ساخت تجهیزات صنعتی اختصاص دارد.</p><h2>بخش‌های ویدیو</h2><ol style=\"list-style:none;padding:0\"><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:00</bdi> آغاز مستند تازه نفس؛ این قسمت امید</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:28</bdi> دوران نوجوانی و آشنایی با رباتیک</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">02:54</bdi> اولین تجربه شرکت در مسابقات رباتیک</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">03:27</bdi> ناکامی در اولین مسابقه و ادامه تلاش</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">05:35</bdi> تحصیل در رشته مهندسی مکانیک دانشگاه علم و صنعت</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">07:54</bdi> انتخاب موضوع پروژه و علاقه به ساخت دستگاه</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">09:16</bdi> طراحی و ساخت دستگاه تست پروتز زانو</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">10:07</bdi> چالش‌های تأمین و ساخت سنسور گشتاور</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">11:09</bdi> شرکت در جشنواره جوان خوارزمی</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">13:23</bdi> تجربه ساخت پرینتر سه‌بعدی</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">15:07</bdi> ربات‌های سورتر پستی و تفکیک هوشمند مرسولات</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">15:57</bdi> ادامه تحصیل در خارج از کشور و انتخاب مسیر آینده</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">18:27</bdi> ظرفیت‌های طراحی و ساخت تجهیزات در ایران</li></ol><p>حسن نصیری خونساری<br><a href=\"https://hassannasiri.ir\" dir=\"ltr\">hassannasiri.ir</a></p>",
  "desc_en": "A documentary on his path, from an early interest in designing and building machines to Sharif University of Technology and industrial projects. It covers the role of Prof. Mohammad Durali and the Creative Workshop of Sharif’s mechanical engineering faculty, and projects such as the postal sorting robots, 3D printers and industrial CNC, and the knee prosthesis constraint and stability test apparatus.",
  "d": "2024-06-05"
 },
 {
  "id": "amoozesh-interview",
  "projects": [],
  "tw": "0xac965d7",
  "aparat": "jpbn48b",
  "poster": "media-amoozesh-aparat.jpg",
  "title_fa": "گفت‌وگو در برنامه‌ی «و اما امروز»",
  "title_en": "Interview on “Va Amma Emrooz”",
  "source_fa": "شبکه‌ی آموزش",
  "source_en": "Amoozesh TV",
  "date_fa": "۲۳ دی ۱۴۰۲",
  "date_en": "13 Jan 2024",
  "desc_fa": "گفت‌وگویی درباره‌ی مسیر زندگی و دوران تحصیل؛ اینکه این مسیر از کجا شروع شد، چه اتفاق‌هایی در سال‌های تحصیل رقم خورد و به کجا رسید، و پروژه‌هایی که در این مسیر انجام شده است.",
  "desc_en": "A conversation about his life and student years: where the path began, what happened along the way and where it led, and the projects built during that time.",
  "d": "2024-01-13"
 },
 {
  "id": "irna-interview",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "url": "https://www.irna.ir/news/85069178/",
  "title_fa": "پروژه‌های دانشجویان باید برگرفته از نیازهای صنعتی باشد",
  "title_en": "Student projects should be drawn from industry needs",
  "source_fa": "خبرگزاری ایرنا",
  "source_en": "IRNA News Agency",
  "date_fa": "۱۸ فروردین ۱۴۰۲",
  "date_en": "7 Apr 2023",
  "more_url": "https://tajrish.news/news/%D8%AE%D8%A8%D8%B1-%D8%A7%D9%86%D8%B1%DA%98%DB%8C-%D9%81%D9%86%D8%A7%D9%88%D8%B1%DB%8C/P46763-%D9%BE%D8%B1%D9%88%DA%98%D9%87-%D9%87%D8%A7%DB%8C-%D8%AF%D8%A7%D9%86%D8%B4%D8%AC%D9%88%DB%8C%D8%A7%D9%86-%D8%A8%D8%A7%DB%8C%D8%AF-%D8%A8%D8%B1%DA%AF%D8%B1%D9%81%D8%AA%D9%87-%D8%A7%D8%B2-%D9%86%DB%8C%D8%A7%D8%B2%D9%87%D8%A7%DB%8C-%D8%B5%D9%86%D8%B9%D8%AA%DB%8C-%D8%A8%D8%A7%D8%B4%D8%AF.html",
  "more_fa": "بازنشر در تجریش‌نیوز ↗",
  "more_en": "Republished by Tajrish News ↗",
  "d": "2023-04-07",
  "poster": "media-irna.jpg",
  "desc_fa": "گفت‌وگو با خبرگزاری ایرنا پس از جشنواره‌ی جوان خوارزمی، درباره‌ی پیوند پروژه‌های دانشجویی با نیازهای واقعی صنعت و تجربه‌ی ساخت دستگاه تست تقید و پایداری پروتز زانو.",
  "desc_en": "An interview with IRNA after the Khwarizmi Youth Award, on linking student projects to real industry needs and the experience of building the knee prosthesis constraint and stability test apparatus."
 },
 {
  "id": "nowruz-knee-test",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "aparat": "cwt1e8t",
  "poster": "media-nowruz.jpg",
  "title_fa": "پروتز زانو چگونه تست می‌شود؟ | گفت‌وگو با حسن نصیری خونساری درباره ساخت دستگاه تست پروتز زانو",
  "title_en": "How is a knee prosthesis tested? An interview with Hassan Nasiri Khonsari",
  "source_fa": "ویژه‌برنامه «نوروز دوست‌داشتنی»",
  "source_en": "Nowruz Doost Dashtani TV special",
  "date_fa": "۲۹ اسفند ۱۴۰۱",
  "date_en": "20 Mar 2023",
  "d": "2023-03-20",
  "desc_fa": "پروتزهای زانو پیش از استفاده در بدن انسان چگونه مورد آزمایش قرار می‌گیرند؟ میزان آزادی حرکت و پایداری آن‌ها چگونه ارزیابی می‌شود؟",
  "desc_en": "Hassan Nasiri Khonsari explains how the test rig built at Sharif University of Technology evaluates the rotational and translational motion of knee implants and their stability.",
  "body_fa": "<p>در این بخش از ویژه‌برنامه «نوروز دوست‌داشتنی»، به مناسبت کسب رتبه دوم بیست‌وچهارمین جشنواره جوان خوارزمی، درباره طراحی و ساخت دستگاه تست تقید و پایداری پروتز زانو صحبت کردم.</p><p>مفصل زانو علاوه بر حرکت خم و راست شدن، دارای حرکات چرخشی و جابه‌جایی‌های دیگری نیز هست. یکی از موضوعات مهم در طراحی پروتزهای زانو، بررسی میزان آزادی و محدودیت این حرکات و ارزیابی پایداری پروتز در شرایط مختلف است.</p><p>در این گفت‌وگوی کوتاه، تلاش کردم به زبان ساده درباره نحوه عملکرد دستگاه، کاربرد آن در ارزیابی پروتزهای تولید داخل و وارداتی، استانداردهای بین‌المللی مرتبط و اهمیت دستیابی به دانش طراحی و ساخت این تجهیزات در کشور توضیح دهم.</p><p>این دستگاه در قالب پروژه کارشناسی ارشد مهندسی مکانیک در دانشگاه صنعتی شریف و با راهنمایی استاد ارجمندم، جناب آقای دکتر محمد دورعلی، طراحی و ساخته شد.</p><h2>بخش‌های ویدیو</h2><ol style=\"list-style:none;padding:0\"><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:00</bdi> معرفی موضوع گفت‌وگو و جشنواره جوان خوارزمی</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:08</bdi> معرفی طرح برگزیده در بخش پژوهش‌های کاربردی</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:16</bdi> دستگاه تست تقید پروتز زانو چیست؟</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:36</bdi> آشنایی با حرکات مختلف مفصل زانو</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">01:04</bdi> بررسی حرکات چرخشی و جابه‌جایی‌های مفصل</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">01:37</bdi> کاربرد دستگاه در آزمایش پروتزهای داخلی و وارداتی</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">02:02</bdi> استاندارد بین‌المللی ASTM و طراحی دستگاه</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">02:15</bdi> هزینه انجام آزمایش‌ها در خارج از کشور و صرفه‌جویی ارزی</li></ol><p>حسن نصیری خونساری<br><a href=\"https://hassannasiri.ir\" dir=\"ltr\">hassannasiri.ir</a></p>"
 },
 {
  "id": "tv1-iran-emrooz",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "tw": "0x5cc2d6f",
  "aparat": "rxzaku4",
  "poster": "media-ch1-aparat.jpg",
  "title_fa": "گفت‌وگو در برنامه‌ی «ایران امروز»",
  "title_en": "Interview on “Iran Emrooz”",
  "source_fa": "شبکه‌ی یک",
  "source_en": "IRIB TV1",
  "date_fa": "۲۱ اسفند ۱۴۰۱",
  "date_en": "12 Mar 2023",
  "d": "2023-03-12",
  "desc_fa": "گفت‌وگو در برنامه‌ی زنده‌ی «ایران امروز» شبکه‌ی یک، پس از کسب مقام دوم بیست‌وچهارمین جشنواره‌ی جوان خوارزمی؛ درباره‌ی مسیر تحصیل و پروژه‌های طراحی و ساخت.",
  "desc_en": "A live interview on IRIB TV1’s “Iran Emrooz” after winning 2nd place at the 24th Khwarizmi Youth Award, on his studies and his design-and-build projects."
 },
 {
  "id": "irinn-special-talk",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "tw": "0x59748e1",
  "poster": "media-ch6-aparat.jpg",
  "title_fa": "پروتز زانو پیش از قرار گرفتن در بدن بیمار چگونه آزمایش می‌شود؟",
  "title_en": "How are knee implants tested before surgery?",
  "source_fa": "شبکه‌ی خبر، «گفت‌وگوی ویژه خبری»",
  "source_en": "IRINN · Special News Interview",
  "date_fa": "۹ اسفند ۱۴۰۱",
  "date_en": "28 Feb 2023",
  "d": "2023-02-28",
  "desc_fa": "تا پیش از ساخت این دستگاه، برای انجام برخی از آزمون‌های تخصصی پروتز زانو، نمونه‌ها به آزمایشگاه‌های خارج از کشور ارسال می‌شدند. نکته جالب اینجاست که هزینه طراحی و ساخت این دستگاه در ایران، کمتر از نصف هزینه انجام یک آزمایش در خارج از کشور بود.",
  "desc_en": "Hassan Nasiri Khonsari explains how the test rig measures force and displacement in multiple directions, compares costs with overseas testing and discusses commercial production.",
  "aparat": "iura682",
  "body_fa": "<p>در این قسمت از برنامه «گفت‌وگوی ویژه خبری»، به مناسبت برگزاری جشنواره بین‌المللی خوارزمی، درباره تجربه طراحی و ساخت دستگاه تست تقید و پایداری پروتز زانو صحبت کردم.</p><p>در این گفت‌وگوی کوتاه، از ضرورت انجام این آزمایش‌ها، نحوه عملکرد دستگاه، اندازه‌گیری نیرو و جابه‌جایی در جهات مختلف و اطلاعاتی که نتایج این آزمون‌ها در اختیار پزشکان و جراحان قرار می‌دهد، گفتم. همچنین به هزینه‌های انجام این آزمایش‌ها در خارج از کشور و مسیر پیش‌روی تجاری‌سازی دستگاه پرداختم.</p><p>📅 تاریخ پخش | ۹ اسفند ۱۴۰۱<br>🎙 حسن نصیری خونساری<br>🌐 <a dir=\"ltr\" href=\"https://hassannasiri.ir\">https://hassannasiri.ir</a></p><h2>بخش‌های ویدیو</h2><ol style=\"list-style:none;padding:0\"><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:00</bdi> مقدمه و آغاز گفت‌وگو</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:42</bdi> معرفی دستگاه تست تقید و پایداری پروتز زانو</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">00:50</bdi> ضرورت ارزیابی پروتزهای زانو</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">01:50</bdi> نحوه عملکرد دستگاه و تحلیل نتایج آزمایش</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">03:15</bdi> انجام آزمایش‌های پروتز زانو در خارج از کشور</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">03:29</bdi> مقایسه هزینه ساخت دستگاه با هزینه آزمایش خارجی</li><li style=\"display:flex;gap:1em;padding-block:.35em;border-bottom:1px solid #8883\"><bdi dir=\"ltr\" style=\"font-variant-numeric:tabular-nums\">03:44</bdi> ساخت صنعتی و مسیر تجاری‌سازی دستگاه</li></ol><p style=\"overflow-wrap:anywhere\">#حسن_نصیری_خونساری #پروتز_زانو #مهندسی_پزشکی #جشنواره_خوارزمی #تجهیزات_پزشکی</p>"
 },
 {
  "id": "khwarizmi-news-14",
  "projects": [
   "knee-prosthesis-test-rig"
  ],
  "aparat": "gshx2fm",
  "poster": "media-news14.jpg",
  "d": "2023-02",
  "upload_date": "2026-12-27",
  "title_fa": "گزارش خبر ۱۴ از اختتامیه‌ی جشنواره‌های خوارزمی و گفت‌وگو با حسن نصیری خونساری",
  "source_fa": "صداوسیما، خبر ساعت ۱۴",
  "date_fa": "اسفند ۱۴۰۱",
  "desc_fa": "گزارش خبر ساعت ۱۴ صداوسیما از مراسم اختتامیه‌ی جشنواره‌های خوارزمی و گفت‌وگو با برگزیدگان این رویداد علمی و فناوری.",
  "body_fa": "<p>در این دوره، طرح طراحی و ساخت دستگاه آزمون تقید و پایداری پروتز زانو موفق به کسب رتبه‌ی دوم بیست‌وچهارمین جشنواره‌ی جوان خوارزمی شد.</p><p>این دستگاه با هدف ارزیابی عملکرد مکانیکی و پایداری مفصل مصنوعی زانو طراحی و ساخته شده است.</p><p>📅 اسفند ۱۴۰۱<br>🌐 <a href=\"https://hassannasiri.ir\" dir=\"ltr\">https://hassannasiri.ir</a></p><p style=\"overflow-wrap:anywhere\">#حسن_نصیری #جشنواره_خوارزمی #مهندسی_مکانیک #مهندسی_پزشکی #پروتز_زانو #طراحی_و_ساخت</p>",
  "title_en": "Khwarizmi awards ceremony and interview with Hassan Nasiri Khonsari",
  "source_en": "IRIB 2 PM News",
  "date_en": "February–March 2023",
  "desc_en": "IRIB reports from the Khwarizmi awards ceremony. The test rig for evaluating knee implant mechanics and stability took second place at the 24th Khwarizmi Youth Award."
 }
];
