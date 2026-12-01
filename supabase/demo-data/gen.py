# Generates demo-seed.sql and photos.json for the Sanad demo data.
import json, uuid, random, sys
random.seed(7)
NS = uuid.UUID('6f0c2b9e-1d3a-4c55-9a77-5a4d0e0d5a11')
def uid(k): return str(uuid.uuid5(NS, k))
def q(s):
    if s is None: return 'null'
    if isinstance(s, bool): return 'true' if s else 'false'
    if isinstance(s, int): return str(s)
    return "'" + str(s).replace("'", "''") + "'"
def arr(xs): return 'array[' + ','.join(q(x) for x in xs) + ']::text[]' if xs else 'null'
IMG = "https://api.thesannad.com/storage/v1/object/public/post-images/"

# ---------- users (all invented) ----------
users = [
 # key, display name, open_to_work
 ('abufahad', 'أبو فهد', False),
 ('rakib', 'রাকিব হাসান', True),
 ('sunil', 'सुनील कुमार', True),
 ('imran', 'عمران اختر', False),
 ('joel', 'Joel Santos', True),
 ('ahmed', 'أحمد سعيد', False),
 ('ramesh', 'Ramesh Thapa', True),
 ('bilal', 'بلال احمد', False),
 ('anwar', 'আনোয়ার হোসেন', False),
 ('maria', 'Maria Dela Cruz', False),
 ('shammari', 'عبدالله الشمري', False),
 ('faisal', 'Faisal Qureshi', False),
 ('priya', 'Priya Nair', False),
 ('yasir', 'ياسر عبدالرحمن', False),
 ('arjun', 'अर्जुन सिंह', False),
 ('sajid', 'ساجد محمود', False),
]
U = {k: uid('user-'+k) for k,_,_ in users}

# ---------- photos ----------
pal = {
 'warm':  {"wall":"#efe4d2","wall2":"#e2d3bb","floor":"#b9a588","skirt":"#d6c7ae","wood":"#8a5a3c","wood2":"#a0714f","blank":"#4f7aa8","blank2":"#c96f5a","curt":"#c9b38a","curt2":"#bfa77b","rug":"#cfb08a","rug2":"#b58f66"},
 'cool':  {"wall":"#e6ecef","wall2":"#d6dfe3","floor":"#c8c2b8","skirt":"#b9c2c7","wood":"#8a5a3c","wood2":"#d9d2c3","blank":"#5b8f6d","blank2":"#9a6aa8","curt":"#8fa9b8","curt2":"#7f99a8","rug":"#ccc","rug2":"#bbb"},
 'sand':  {"wall":"#f3ead8","wall2":"#e8dbc2","floor":"#a8876a","skirt":"#d8c8aa","wood":"#6e4a32","wood2":"#a0714f","blank":"#3e6f8f","blank2":"#a8504a","curt":"#e0c9a0","curt2":"#d3b98c","rug":"#b44a3c","rug2":"#e5c07b"},
 'mint':  {"wall":"#e3efe8","wall2":"#d2e2d8","floor":"#bfb39f","skirt":"#c4d4ca","wood":"#7a5a40","wood2":"#cfc4ad","blank":"#d98b3a","blank2":"#4a6fa5","curt":"#f2f2ee","curt2":"#e4e4de","rug":"#6f8f9f","rug2":"#e9e1cf"},
 'rose':  {"wall":"#f4e6e3","wall2":"#e9d4cf","floor":"#c9b6a3","skirt":"#dcc6bf","wood":"#9a6f55","wood2":"#efe6dc","blank":"#c56d86","blank2":"#7d9bc4","curt":"#e9c9c4","curt2":"#ddb9b3","rug":"#e8d7c4","rug2":"#c9a98a"},
 'grey':  {"wall":"#e9e9e6","wall2":"#dadad5","floor":"#a9a49b","skirt":"#c9c9c3","wood":"#5d5f63","wood2":"#c9c3b6","blank":"#2f5d7c","blank2":"#7a8c4a","curt":"#9aa5ad","curt2":"#8a959d","rug":"#b9b2a4","rug2":"#8f877a"},
 'kitw':  {"wall":"#f1efe9","wall2":"#e4e1d8","floor":"#9c9488","skirt":"#cfcabd","wood":"#8a5a3c","wood2":"#b88a5e"},
 'kitg':  {"wall":"#eef1f0","wall2":"#dfe4e2","floor":"#8f8a82","skirt":"#c8ccc9","wood":"#555","wood2":"#6f7f86"},
}
photos = []
def ph(name, kind, p, **extra):
    d = {"name": name, "kind": kind, "c": pal[p]}; d.update(extra); photos.append(d); return name + '.jpg'

# ---------- housing ----------
# (key, city, rent, type, gender, nat, bills, desc, poster, hours_ago, photos)
H = [
 ('r01','Riyadh',350,'bed','male','Bangladeshi',True,
  'বাথা এলাকায় বেড স্পেস খালি আছে। এসি, ওয়াইফাই আর রান্নাঘর আছে। বিদ্যুৎ ও পানির বিল ভাড়ার মধ্যে। মসজিদ ও বাস স্টপ হাঁটা দূরত্বে।',
  'anwar', 1, [('bunk','cool'),('kitchen','kitw'),('bunk','grey')]),
 ('r02','Riyadh',1300,'private','any','Any',False,
  'غرفة خاصة مؤثثة في حي الملز، قريبة من محطة المترو. مدخل مستقل وحمام خاص. الكهرباء على الساكن. العقد عن طريق منصة إيجار.',
  'abufahad', 9, [('private','warm'),('kitchen','kitg'),('private','sand')]),
 ('r03','Jeddah',600,'shared','male','Indian',True,
  'अज़ीज़िया में दो लोगों का कमरा, एक बेड खाली है। एसी, वाई-फ़ाई और साझा रसोई। बिल किराए में शामिल। शांत और साफ़-सुथरे लोग चाहिए।',
  'sunil', 20, [('shared','sand'),('kitchen','kitw')]),
 ('r04','Jeddah',1100,'private','female','Filipino',False,
  'Private room for one lady in Al Rehab, family building with a security guard. Close to supermarkets and the hospital. Kitchen shared with two Filipina nurses.',
  'maria', 30, [('private','rose'),('private','mint'),('kitchen','kitw')]),
 ('r05','Dammam/Khobar',700,'shared','male','Pakistani',True,
  'دمام، الفیصلیہ میں شیئرڈ کمرہ۔ دو بستر، اے سی، وائی فائی۔ بجلی اور پانی کرایے میں شامل۔ صنعتی علاقے کی بس گلی کے کونے سے ملتی ہے۔',
  'bilal', 44, [('shared','warm'),('shared','grey')]),
 ('r06','Dammam/Khobar',400,'bed','male','Any',True,
  'Bed space near Dammam second industrial city bus route. Bunk beds, 6 people per room, big kitchen, washing machine. Bills included. Available from the 1st.',
  'faisal', 52, [('bunk','grey'),('bunk','cool'),('kitchen','kitg')]),
 ('r07','Makkah',550,'shared','male','Arab',True,
  'غرفة مشتركة في حي العزيزية بمكة لشخصين، يوجد سرير فاضي. قريبة من مواقف الحافلات. مكيف وثلاجة وغسالة. الفواتير داخل الإيجار.',
  'ahmed', 70, [('shared','mint')]),
 ('r08','Madinah',900,'private','male','Any',False,
  'مدینہ منورہ میں قربان کے علاقے میں نجی کمرہ۔ مسجد نبوی تک بس سے 15 منٹ۔ کچن اور باتھ روم دو لوگوں کے ساتھ شیئر۔',
  'sajid', 96, [('private','grey'),('kitchen','kitw')]),
 ('r09','Hail',450,'shared','male','Any',True,
  'غرفة مشتركة في حائل قريبة من المنطقة الصناعية. مكيف جديد وإنترنت. يفضل العاملين في الورش. الفواتير مشمولة.',
  'shammari', 120, [('shared','sand'),('shared','warm')]),
 ('r10','Riyadh',650,'shared','male','Indian',True,
  'Shared room in Al Olaya for 2 people, one bed free. Walking distance to the metro and Lulu. Clean flat, no smoking inside. Bills and Wi-Fi included.',
  'arjun', 140, [('shared','cool'),('kitchen','kitg'),('shared','mint')]),
 ('r11','Dammam/Khobar',1500,'private','female','Any',False,
  'Furnished private room in Al Khobar for a working woman, 10 minutes from the corniche. Ladies-only flat, CCTV at the entrance, own bathroom.',
  'priya', 170, [('private','rose'),('private','warm')]),
 ('r12','Riyadh',300,'bed','male','Pakistani',True,
  'ریاض، النسیم میں بیڈ اسپیس۔ کمرے میں چار لوگ، اے سی اور وائی فائی۔ کرایہ 300 ریال، بل شامل۔ صرف کام کرنے والے بھائی۔',
  'imran', 200, [('bunk','warm')]),
 ('r13','Jeddah',380,'bed','male','Bangladeshi',True,
  'জেদ্দার শারাফিয়ায় বেড স্পেস। বাংলাদেশি ভাইদের সাথে থাকা, রান্নার ব্যবস্থা আছে। বিল ভাড়ার মধ্যে।',
  'rakib', 240, [('bunk','mint'),('kitchen','kitw')]),
]
# ---------- tips ----------
G = [
 ('g01','نصيحة: تأكد من صلاحية إقامتك بنفسك من تطبيق أبشر أفراد. إذا قربت تنتهي كلم صاحب العمل قبلها بوقت، لأن تجديدها ورسومها على صاحب العمل.', None, 'yasir', 7),
 ('g02','Before you sign anything new, open the Qiwa platform and check your employment contract there: salary, job title and contract length should match what you were promised.', None, 'joel', 14),
 ('g03','اپنا پاسپورٹ اپنے پاس رکھیں۔ سعودی قانون کے مطابق کمپنی آپ کا پاسپورٹ آپ کی مرضی کے بغیر نہیں رکھ سکتی۔', 'Pakistani', 'imran', 26),
 ('g04','गर्मियों में (15 जून से 15 सितंबर) दोपहर 12 से 3 बजे तक धूप में बाहर काम करवाना मना है। पानी पीते रहें और छाँव में आराम करें।', 'Indian', 'sunil', 60),
 ('g05','দেশে টাকা পাঠাতে শুধু লাইসেন্সপ্রাপ্ত ব্যাংক বা এক্সচেঞ্জ অ্যাপ ব্যবহার করুন। হুন্ডি বা অচেনা লোকের মাধ্যমে পাঠানো বেআইনি এবং টাকা হারানোর ঝুঁকি আছে।', 'Bangladeshi', 'anwar', 80),
 ('g06','End-of-service reward: half a month\'s wage for each of your first 5 years, then a full month for every year after. Keep copies of your contract and salary slips.', None, 'faisal', 110),
 ('g07','الراتب لازم ينزل في حسابك البنكي كل شهر. إذا تأخر، تقدر تقدم شكوى عن طريق وزارة الموارد البشرية أو تتصل على 19911.', None, 'ahmed', 150),
 ('g08','Domestic workers: your contract and salary are registered on the Musaned platform. Ask your employer for a copy and save the agency\'s phone number.', 'Filipino', 'maria', 190),
]

# ---------- community questions ----------
# (key, cat, question, poster, hours_ago, votes, [(replier, text, hours_after, [voters])])
F = [
 ('q01','Legal','میری کمپنی نے دو مہینے سے تنخواہ نہیں دی۔ میں کیا کروں؟','bilal',4,6,[
   ('yasir','قدّم شكوى في منصة "ودّي" للتسوية الودية التابعة لوزارة الموارد البشرية، وإذا ما انحلت تتحول للمحكمة العمالية. احتفظ بكشف حسابك البنكي كدليل.',1,['bilal','imran','sajid','faisal']),
   ('faisal','Same happened to me last year. File the complaint online and keep screenshots of every salary message. It took about a month but I got paid.',2,['bilal','joel']),
 ]),
 ('q02','Housing','Is 600 SAR a fair price for a shared room in Jeddah?','joel',10,3,[
   ('sunil','In Aziziyah and Sharafiyah 500 to 700 is normal for a shared room with bills included. Above 800 should be a private room.',1,['joel','arjun']),
   ('rakib','Ask if electricity is included. In summer the AC bill can be big.',3,['joel']),
 ]),
 ('q03','Jobs','मैं अपनी नौकरी बदलना चाहता हूँ। क्या स्पॉन्सर की इजाज़त ज़रूरी है?','arjun',22,5,[
   ('yasir','الحين نقل الخدمات يتم عن طريق منصة قوى، وفيه حالات تقدر تنتقل فيها بدون موافقة صاحب العمل الحالي. افتح خدمة نقل الخدمات في قوى وشوف الشروط اللي تنطبق عليك.',2,['arjun','sunil','ramesh']),
   ('sunil','मैंने पिछले साल क़िवा से ट्रांसफ़र किया था। नए मालिक का ऑफ़र पहले क़िवा पर आता है, फिर आप उसे स्वीकार करते हैं।',4,['arjun']),
 ]),
 ('q04','General life','বাংলাদেশে টাকা পাঠানোর সবচেয়ে ভালো উপায় কী?','rakib',35,4,[
   ('anwar','ব্যাংকের অ্যাপ থেকে পাঠান, রেট ভালো আর রসিদ থাকে। সরকার বৈধ পথে পাঠানোয় প্রণোদনাও দেয়।',1,['rakib','ramesh']),
   ('joel','Use a licensed bank or exchange app and compare the rate and fee before sending. Never use hawala.',5,['rakib']),
 ]),
 ('q05','Before arrival','سعودیہ آنے سے پہلے کون سے کاغذات ساتھ لاؤں؟','sajid',48,7,[
   ('imran','پاسپورٹ (کم از کم چھ مہینے کی مدت)، ویزا کی کاپی، معاہدے کی کاپی، تعلیمی اور تجربے کے سرٹیفکیٹ تصدیق شدہ، اور میڈیکل رپورٹ۔ سب کی فوٹو اپنے فون میں بھی رکھیں۔',2,['sajid','bilal','faisal']),
   ('priya','Also bring a few passport photos with a white background. You will need them for the Iqama and the bank.',6,['sajid']),
 ]),
 ('q06','Legal','انتهت إقامتي وصاحب العمل ما جددها، هل الغرامة علي أنا؟','ahmed',60,5,[
   ('yasir','رسوم تجديد الإقامة ورخصة العمل على صاحب العمل حسب نظام العمل. كلّمه كتابيًا واحتفظ بالرسائل، وإذا ما تجاوب قدّم شكوى في وزارة الموارد البشرية.',1,['ahmed','shammari','sajid']),
 ]),
 ('q07','Housing','Is the Batha area safe for bed space? I start work in Riyadh next month.','ramesh',75,2,[
   ('anwar','Batha is busy but OK. Keep your passport and money locked, and choose a room where the other people work, not just visit.',2,['ramesh']),
   ('abufahad','اطلب عقد عن طريق إيجار حتى لو كانت غرفة، يحفظ حقك وحق المؤجر.',8,['ramesh','yasir']),
 ]),
 ('q08','Before arrival','एजेंट वीज़ा के लिए मुझसे पैसे माँग रहा है। क्या यह सही है?','arjun',100,8,[
   ('joel','Be very careful. Your employer is supposed to pay the recruitment and visa costs. Check your visa number on the official Saudi visa website before paying anyone.',1,['arjun','sunil','ramesh','rakib']),
   ('sunil','मुझसे भी ऐसा ही कहा गया था। मैंने सिर्फ़ सरकारी लाइसेंस वाली एजेंसी से बात की और रसीद ली।',3,['arjun']),
 ]),
 ('q09','General life','هل التأمين الطبي إلزامي على الكفيل؟','shammari',130,3,[
   ('yasir','نعم، التأمين الصحي للعامل الوافد إلزامي ويتحمله صاحب العمل. تقدر تتأكد من تأمينك من موقع مجلس الضمان الصحي برقم الإقامة.',1,['shammari','ahmed']),
 ]),
 ('q10','Jobs','ওভারটাইম করলে কত টাকা পাওয়ার কথা?','anwar',160,6,[
   ('faisal','By the labour law overtime is paid at your hourly wage plus 50% of your basic wage. Ask HR to show it on your salary slip.',2,['anwar','rakib','joel']),
 ]),
 ('q11','Housing','بغیر کرایہ نامہ کے کمرہ لینا ٹھیک ہے؟','faisal',185,2,[
   ('bilal','کوشش کریں کہ "ایجار" پلیٹ فارم پر معاہدہ ہو۔ ورنہ کم از کم رسید اور مالک کا نمبر ضرور لیں۔',3,['faisal']),
 ]),
 ('q12','Legal','How many days of annual leave do I get?','priya',210,4,[
   ('yasir','21 days a year, and 30 days once you have worked for the same employer for 5 years. The leave is paid.',1,['priya','maria','joel']),
   ('maria','Ask for it in writing and plan it with your manager early, especially before Ramadan.',4,['priya']),
 ]),
 ('q13','Before arrival','What is the weather like in Dammam in December? Do I need a jacket?','ramesh',28,0,[]),
 ('q14','General life','ریاض میں سستا انٹرنیٹ پیکج کون سا ہے؟','sajid',40,0,[]),
]

# ---------- buddies ----------
B = [
 ('yasir',['Paperwork','Orientation'],'أساعد في معاملات أبشر وقوى وأشرح نظام العمل بالعربي. مرحبًا بأي أحد يحتاج مساعدة.',6),
 ('anwar',['Housing','Orientation'],'রিয়াদে ৮ বছর আছি। থাকার জায়গা খুঁজতে আর শহর চিনতে সাহায্য করি।',30),
 ('sunil',['Housing'],'Jeddah में कमरा ढूँढने में मदद करता हूँ। हिंदी और अंग्रेज़ी बोलता हूँ।',55),
 ('maria',['Orientation','Paperwork'],'Helping new Filipina workers in Jeddah settle in: bank account, SIM card, iqama questions.',90),
 ('imran',['Housing','Paperwork'],'ریاض میں نئے آنے والے بھائیوں کی رہائش اور کاغذات میں مدد کرتا ہوں۔',125),
 ('abufahad',['Housing'],'مؤجر في الرياض. أساعد في عقود إيجار وأجاوب على أسئلة السكن.',160),
]

# ---------- room videos ----------
# Short walkthrough clips made from drawn frames (see make-videos.sh). Each belongs
# to a demo account like every other post.
# (key, city, rent, type, gender, nat, bills, desc, poster, hours_ago, frames)
V = [
 ('v01','Riyadh',800,'shared','male','Any',True,
  'Video tour: shared room in Al Malaz, 2 beds, big window, AC and a full kitchen. One bed free from next week.',
  'ramesh', 2, [('shared','mint'),('kitchen','kitw'),('shared','sand')]),
 ('v02','Jeddah',1200,'private','female','Any',False,
  'فيديو للغرفة: غرفة خاصة للنساء في حي الصفا، مؤثثة بالكامل مع مكتب ودولاب. قريبة من المستشفى والسوبرماركت.',
  'priya', 12, [('private','rose'),('private','warm'),('kitchen','kitw')]),
 ('v03','Dammam/Khobar',450,'bed','male','Pakistani',True,
  'ویڈیو دیکھیں: دمام میں بیڈ اسپیس، کمرے میں چار لوگ۔ اے سی، وائی فائی اور کچن سب شامل۔',
  'sajid', 36, [('bunk','warm'),('bunk','cool'),('kitchen','kitg')]),
 ('v04','Makkah',650,'shared','male','Bangladeshi',True,
  'ভিডিও: মক্কার আজিজিয়ায় শেয়ার রুম, দুইজনের জন্য। এসি, ফ্রিজ আর রান্নাঘর আছে। বিল ভাড়ার মধ্যে।',
  'rakib', 64, [('shared','grey'),('kitchen','kitg')]),
]

# ---------- comments on rooms, videos and tips ----------
# (post key, commenter, text, minutes_ago)
C = [
 ('r01','rakib','ভাই, রুমে কতজন থাকে? আমি আগামী মাসে আসছি।',50),
 ('r01','anwar','একটা রুমে ৬ জন, সবাই কাজ করে। হোয়াটসঅ্যাপে মেসেজ দিন।',40),
 ('r02','yasir','الغرفة شكلها نظيفة، هل فيه موقف سيارة؟',300),
 ('r02','abufahad','إيه فيه موقف داخل العمارة.',280),
 ('r03','arjun','क्या खाना बनाने की जगह अलग है?',600),
 ('r04','priya','Is the building close to the bus stop?',1100),
 ('r04','maria','Yes, about 5 minutes walking.',1050),
 ('r05','faisal','کرایہ تھوڑا کم ہو سکتا ہے؟',1900),
 ('r06','ramesh','Is the bus to the industrial city free or paid by the worker?',2500),
 ('r10','sunil','Nice place, close to the metro.',7000),
 ('v01','joel','Great video, now I can see the room before visiting.',60),
 ('v01','arjun','Is the free bed the one by the window?',45),
 ('v01','ramesh','Yes, the one by the window.',30),
 ('v02','maria','Beautiful room! Is it for working women only?',500),
 ('v02','priya','نعم، للنساء العاملات فقط.',480),
 ('v03','bilal','بھائی کیا ابھی جگہ خالی ہے؟',1500),
 ('v03','sajid','جی ہاں، ایک بیڈ خالی ہے۔',1400),
 ('v04','anwar','ভিডিওটা খুব কাজের, ধন্যবাদ ভাই।',3000),
 ('g01','ahmed','معلومة مهمة، شكرًا.',300),
 ('g02','maria','I checked my contract on Qiwa after reading this. Thank you!',700),
 ('g03','bilal','بالکل صحیح، میں نے بھی اپنا پاسپورٹ واپس لیا۔',1500),
 ('g04','arjun','बहुत ज़रूरी जानकारी, धन्यवाद।',3500),
 ('g05','rakib','ঠিক বলেছেন, ব্যাংক অ্যাপই নিরাপদ।',4700),
 ('g06','joel','Good to know, I didn\'t know about the 5 years rule.',6500),
]

# ---------- photo naming ----------
listing_photos = {}
video_frames = []
for key, *_rest, phs in H:
    names = []
    for n,(kind,p) in enumerate(phs):
        extra = {}
        if kind != 'kitchen':
            extra = {"win": random.choice([560,600,640]), "acx": random.choice([80,120,180])}
        names.append(ph(f'demo-{key}-{n+1}', kind, p, **extra))
    listing_photos[key] = names

out = []
w = out.append
w("-- Sanad demo data. Generated by gen.py. Every name, number and post is invented.")
w("-- :demo_wa is the WhatsApp number shown on demo rooms, buddies and open-to-work members.")
w("-- Answer and vote times are 'just now' because the Top Helpers board only counts the current month; the app never shows those times.")
w("begin;")
for k, name, otw in users:
    w(f"insert into app_users (id, created_at, username, name, open_to_work, employer_contact_whatsapp) values ({q(U[k])}, now() - interval '30 days', {q('demo_'+k)}, {q(name)}, {q(otw)}, {":'demo_wa'" if otw else 'null'});")
for key, *_rest, frames in V:
    for n,(kind,p) in enumerate(frames):
        extra = {} if kind == 'kitchen' else {"win": random.choice([560,600,640]), "acx": random.choice([80,120,180])}
        ph(f'frame-{key}-{n+1}', kind, p, **extra)
    video_frames.append({"video": f'demo-{key}.mp4', "frames": [f'frame-{key}-{n+1}.jpg' for n in range(len(frames))]})
for key, city, rent, rt, gender, nat, bills, desc, poster, hrs, _ in H:
    pics = listing_photos[key]
    urls = [IMG+p for p in pics]
    w(f"insert into housing_listings (id, created_at, post_type, city, rent, room_type, gender_pref, nationality_pref, bills_included, description, whatsapp, media_url, media_urls, poster_role, poster_user_id) values ({q(uid('l-'+key))}, now() - interval '{hrs} hours', 'housing', {q(city)}, {rent}, {q(rt)}, {q(gender)}, {q(nat)}, {q(bills)}, {q(desc)}, :'demo_wa', {q(urls[0])}, {arr(urls) if len(urls)>1 else 'null'}, {q(dict((a,b) for a,b,_ in users)[poster])}, {q(U[poster])});")
names = dict((a,b) for a,b,_ in users)
for key, desc, nat, poster, hrs in G:
    w(f"insert into housing_listings (id, created_at, post_type, description, nationality_target, poster_role, poster_user_id) values ({q(uid('g-'+key))}, now() - interval '{hrs} hours', 'guide', {q(desc)}, {q(nat)}, {q(names[poster])}, {q(U[poster])});")
for key, cat, question, poster, hrs, votes, replies in F:
    pid = uid('q-'+key)
    w(f"insert into forum_posts (id, created_at, category, question, posted_by, votes, poster_user_id) values ({q(pid)}, now() - interval '{hrs} hours', {q(cat)}, {q(question)}, {q(names[poster])}, {votes}, {q(U[poster])});")
    for n,(rep, text, after, voters) in enumerate(replies):
        rid = uid(f'r-{key}-{n}')
        at = max(hrs - after, 0)
        w(f"insert into forum_replies (id, post_id, reply_text, poster_user_id, created_at, votes) values ({q(rid)}, {q(pid)}, {q(text)}, {q(U[rep])}, now() - interval '{len(replies)-n} minutes', {len(voters)});")
        for v in voters:
            w(f"insert into forum_reply_votes (reply_id, user_id, created_at) values ({q(rid)}, {q(U[v])}, now());")
for k, areas, bio, hrs in B:
    w(f"insert into buddies (id, created_at, user_id, help_areas, bio, whatsapp) values ({q(uid('b-'+k))}, now() - interval '{hrs} hours', {q(U[k])}, {arr(areas)}, {q(bio)}, :'demo_wa');")
VID = "https://api.thesannad.com/storage/v1/object/public/listing-videos/"
for key, city, rent, rt, gender, nat, bills, desc, poster, hrs, _ in V:
    w(f"insert into housing_listings (id, created_at, post_type, city, rent, room_type, gender_pref, nationality_pref, bills_included, description, whatsapp, video_url, poster_role, poster_user_id) values ({q(uid('l-'+key))}, now() - interval '{hrs} hours', 'housing', {q(city)}, {rent}, {q(rt)}, {q(gender)}, {q(nat)}, {q(bills)}, {q(desc)}, :'demo_wa', {q(VID+'demo-'+key+'.mp4')}, {q(names[poster])}, {q(U[poster])});")
post_ids = {k: uid('l-'+k) for k,*_ in H+V}
post_ids.update({k: uid('g-'+k) for k,*_ in G})
for n,(key, who, text, mins) in enumerate(C):
    w(f"insert into listing_comments (id, created_at, listing_id, user_id, body) values ({q(uid(f'c-{n}'))}, now() - interval '{mins} minutes', {q(post_ids[key])}, {q(U[who])}, {q(text)});")
w("commit;")
open(sys.argv[1]+'/demo-seed.sql','w').write('\n'.join(out)+'\n')
json.dump(photos, open(sys.argv[1]+'/photos.json','w'))
json.dump(video_frames, open(sys.argv[1]+'/videos.json','w'))
print(len(users),'users',len(H),'rooms',len(G),'tips',len(F),'questions',sum(len(f[6]) for f in F),'answers',len(B),'buddies',len([p for p in photos if not p['name'].startswith('frame-')]),'photos',len(V),'videos',len(C),'comments')
