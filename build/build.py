import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from svgs import DENTAL, SALON, CAFE

OUT = os.path.join(HERE, '..') + '/'
T = open(os.path.join(HERE, 'template.html')).read()

PHONE = '+91 00000 00000'   # placeholder: put the shop's number here
WA = '910000000000'         # placeholder: country code + number, digits only

def theme(d):
    return ';'.join(f'--{k}:{v}' for k, v in d.items())

SITES = []

# ---------------------------------------------------------------- DENTAL
SITES.append(dict(
    file='dental-clinic-demo.html',
    title='Tidewater Dental Studio | Dentist in Kodibag, Karwar',
    desc='Dental clinic in Kodibag, Karwar. Check-ups, cleaning, root canal, crowns, implants and braces with clear prices. Book on WhatsApp in 30 seconds.',
    search='A one-page demo website for a dental clinic, in teal, navy and soft aqua. Visitors see treatments with prices, opening hours, reviews and FAQs, and book on WhatsApp. It looks like a modern clinic landing page with a tooth illustration and a sticky bottom contact bar.',
    themecolor='#0b2545', favbg='0e9f9a', favletter='T',
    fonts='https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Sora:wght@600;700&display=swap',
    theme=theme({'p':'#0e9f9a','pd':'#0b2545','s':'#ecfbf9','s2':'#e4f4fb','a':'#16c2b3','aink':'#06302d','ac':'#0a7c78','a2':'#7ff0e3',
                 'ink':'#10243a','muted':'#4a5d6e','line':'#cfe3e1','hero':'linear-gradient(140deg,#effcfa 0%,#c4efea 50%,#8fdbd4 100%)',
                 'hink':'#0b2545','hink2':'#23476b','bl1':'rgba(14,159,154,.42)','bl2':'rgba(11,37,69,.22)','bl3':'rgba(255,255,255,.85)',
                 'ring':'rgba(22,194,179,.55)','fd':"'Sora',system-ui,sans-serif",'fb':"'Inter',system-ui,sans-serif",'fdw':'700'}),
    svg=DENTAL,
    config=dict(
        demoNote='Demo website by Kraft & Co Digital · sample clinic, sample details',
        name='Tidewater Dental Studio',
        logoLetter='T',
        tagline='Book your dental visit in 30 seconds on WhatsApp. Clear prices, evening slots, a calm clinic.',
        area='Kodibag, Karwar',
        address='1st floor, Sea View Complex, Kodibag Road, Karwar, Karnataka 581303',
        mapsLink='',
        landmarks=['2 minutes from Kodibag bus stop', 'Opposite the main market road', 'Parking space in front'],
        phone=PHONE, whatsapp=WA, timeZone='Asia/Kolkata',
        waMessage='Hi, I want a dental appointment.',
        waButton='Book on WhatsApp',
        rating=4.9, reviewCount=212,
        hours={'1':[['10:00','13:30'],['17:00','20:30']],'2':[['10:00','13:30'],['17:00','20:30']],'3':[['10:00','13:30'],['17:00','20:30']],
               '4':[['10:00','13:30'],['17:00','20:30']],'5':[['10:00','13:30'],['17:00','20:30']],'6':[['10:00','13:30'],['17:00','20:30']],'0':[['10:00','13:00']]},
        hoursShort='Mon–Sat 10 AM–1:30 PM, 5–8:30 PM · Sun 10 AM–1 PM',
        ticker=['Evening slots till 8:30 PM', 'Digital X-ray in the clinic', 'Kids welcome', 'UPI, cards and cash accepted', 'Open on Sunday mornings', 'Book on WhatsApp in 30 seconds'],
        offers=[{'badge':'FREE','text':'Check-up with any cleaning this month'},{'badge':'20% OFF','text':'Teeth whitening till 31 January'}],
        labels=dict(
            servicesLabel='treatments & prices', servicesTitle='Clear prices, no surprises',
            servicesSub='Tap any treatment to ask about it on WhatsApp. The doctor confirms the final plan and price after a check-up.',
            rowMessage='Hi, I want to ask about:',
            priceNote='Prices are starting prices. Your exact cost depends on your check-up and is told to you before treatment.',
            whyTitle='Care you can feel good about', galleryTitle='Inside the clinic', reviewsTitle='What patients say',
            reviewsNote='Sample reviews for this demo. Your real Google reviews go here.',
            aboutLabel='your dentist', finalTitle='Ready to book your visit?',
            finalSub='Send us a message and we will reply with the next free slot.'),
        services=[
            {'title':'Check-up & cleaning','icon':'tooth','items':[
                {'name':'Consultation & check-up','price':'₹300'},
                {'name':'Scaling & polishing','price':'₹1,200','tag':'Most Booked'},
                {'name':'Digital X-ray (single)','price':'₹250'},
                {'name':'Tooth extraction','price':'from ₹800'}]},
            {'title':'Fillings, RCT & crowns','icon':'shield','items':[
                {'name':'Tooth-coloured filling','price':'from ₹1,000'},
                {'name':'Root canal treatment','price':'from ₹4,500','tag':'Popular'},
                {'name':'Metal-ceramic crown','price':'from ₹5,000'},
                {'name':'Zirconia crown','price':'from ₹9,000'}]},
            {'title':'Smile & replacement','icon':'spark','items':[
                {'name':'Teeth whitening','price':'from ₹6,000'},
                {'name':'Dental implant','price':'from ₹25,000','note':'Fixed replacement for a missing tooth'},
                {'name':'Braces','price':'from ₹30,000'},
                {'name':'Clear aligners','price':'from ₹55,000'}]},
            {'title':'Kids dentistry','icon':'heart','items':[
                {'name':'Kids check-up','price':'₹300'},
                {'name':'Fluoride application','price':'₹800'},
                {'name':'Pit & fissure sealant (per tooth)','price':'₹700'}]}],
        why=[
            {'icon':'shield','title':'Sterilised every time','text':'Instruments are sterilised for every patient. Single-use items are never reused.'},
            {'icon':'rupee','title':'Price told first','text':'You hear the full plan and cost before any treatment starts.'},
            {'icon':'clock','title':'Evening slots','text':'Open till 8:30 PM on weekdays, so you can come after work or school.'},
            {'icon':'heart','title':'Calm and unhurried','text':'We explain each step and go at your pace. Nervous patients are welcome.'}],
        stats=[{'n':12,'suffix':'+','label':'Years of practice'},{'n':4.9,'decimals':1,'label':'Google rating'},{'n':212,'label':'Google reviews'}],
        gallery=[{'label':'Reception','icon':'home','img':''},{'label':'Treatment room','icon':'tooth','img':''},{'label':'Sterilisation area','icon':'shield','img':''},
                 {'label':'Kids corner','icon':'heart','img':''},{'label':'Digital X-ray','icon':'spark','img':''}],
        tileColors=[['#0e9f9a','#0b2545'],['#2bc4b6','#0e6e8c'],['#0b2545','#16c2b3'],['#5fd3c6','#0e9f9a'],['#0e6e8c','#0b2545']],
        testimonials=[
            {'name':'Priya N.','meta':'Scaling & polishing','stars':5,'text':'The doctor explained everything before starting, and the price was exactly what she told me. Clinic is very clean.'},
            {'name':'Rohan D.','meta':'Root canal treatment','stars':5,'text':'I was nervous, but they went slowly and checked on me the whole time. Got an evening slot after office.'},
            {'name':'Fatima S.','meta':'Kids check-up','stars':5,'text':'My son actually likes coming here. Booking on WhatsApp took one minute.'},
            {'name':'Vikram K.','meta':'Crown','stars':5,'text':'Clear about the options and costs. No pushing for expensive treatment.'}],
        about=dict(title='Meet Dr. Ananya', initials='A', photo='', sign='Dr. Ananya, lead dentist', text=[
            'Dr. Ananya started Tidewater Dental Studio to give Karwar a clinic where people feel at ease and always know what they are paying for.',
            'Every visit starts with a proper check-up and a simple explanation of your options, so you can decide with no pressure.']),
        faq=[
            {'q':'How much does a check-up cost?','a':'A consultation and check-up is ₹300. If you need treatment, the doctor tells you the full plan and price first.'},
            {'q':'How do I book an appointment?','a':'Tap any WhatsApp button, send your name and a time that suits you, and we reply with the next free slot.'},
            {'q':'Do you see children?','a':'Yes. We see kids for check-ups, fluoride and sealants, and we keep visits short and friendly.'},
            {'q':'What payment modes do you accept?','a':'UPI, debit and credit cards, and cash. For bigger treatments we can send a secure Razorpay payment link.'},
            {'q':'I have tooth pain. Can I come today?','a':'Message us on WhatsApp. We keep a few slots open each day for pain and urgent visits.'}],
    )))

# ---------------------------------------------------------------- SALON
SITES.append(dict(
    file='salon-demo.html',
    title='Rosella Beauty Lounge | Salon & Spa in Fatorda, Margao',
    desc='Hair, skin, nails and bridal makeup in Fatorda, Margao. Clear prices, home service available. Book your slot on WhatsApp in 30 seconds.',
    search='A one-page demo website for a beauty salon and spa, in blush, rose, gold and cream. Visitors browse hair, skin, nail and bridal services with prices, see offers and reviews, and book on WhatsApp. It looks like a glossy salon landing page with a gold mirror illustration.',
    themecolor='#4a1426', favbg='c2416b', favletter='R',
    fonts='https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,700;1,600&display=swap',
    theme=theme({'p':'#c2416b','pd':'#4a1426','s':'#fff5ef','s2':'#fde8ec','a':'#c9a14a','aink':'#2a1a05','ac':'#a3325a','a2':'#f3cf7a',
                 'ink':'#2b1720','muted':'#6b5560','line':'#f0d3da','hero':'linear-gradient(150deg,#fff4ef 0%,#fbd6dc 50%,#f2a9bb 100%)',
                 'hink':'#4a1426','hink2':'#6e2a40','bl1':'rgba(201,161,74,.4)','bl2':'rgba(194,65,107,.3)','bl3':'rgba(255,255,255,.85)',
                 'ring':'rgba(201,161,74,.55)','fd':"'Playfair Display',Georgia,serif",'fb':"'Jost',system-ui,sans-serif",'fdw':'700'}),
    svg=SALON,
    config=dict(
        demoNote='Demo website by Kraft & Co Digital · sample salon, sample details',
        name='Rosella Beauty Lounge',
        logoLetter='R',
        tagline='Book your glow-up in 30 seconds on WhatsApp. Hair, skin, nails and bridal, all under one roof.',
        area='Fatorda, Margao',
        address='Shop 4, Palm Court, near Fatorda Stadium road, Margao, Goa 403602',
        mapsLink='',
        landmarks=['5 minutes from Fatorda Stadium', 'Ground floor, easy entry', 'Two-wheeler parking outside'],
        phone=PHONE, whatsapp=WA, timeZone='Asia/Kolkata',
        waMessage='Hi, I want to book a salon appointment.',
        waButton='Book on WhatsApp',
        rating=4.8, reviewCount=164,
        hours={str(d):[['10:00','20:30']] for d in range(1,7)} | {'0':[['11:00','19:00']]},
        hoursShort='Open all 7 days · Mon–Sat 10 AM–8:30 PM · Sun 11 AM–7 PM',
        ticker=['Walk-ins welcome', 'Home service available', 'Open all 7 days', 'Bridal trials on request', 'Happy Hours: weekdays 12–4 PM', 'UPI and cards accepted'],
        offers=[{'badge':'30% OFF','text':'Hair spa on your first visit'},{'badge':'Happy Hours','text':'15% off weekdays 12–4 PM'}],
        labels=dict(
            servicesLabel='services & prices', servicesTitle='Pick your pamper',
            servicesSub='Tap any service to book it straight on WhatsApp.',
            rowMessage='Hi, I want to book:',
            priceNote='Prices can change with hair length and products. We tell you the final price before we start.',
            whyTitle='Why our clients keep coming back', galleryTitle='Our space & work', reviewsTitle='Loved by our clients',
            reviewsNote='Sample reviews for this demo. Your real Google reviews go here.',
            aboutLabel='meet the owner', finalTitle='Ready for your glow-up?',
            finalSub='Message us your service and time. We confirm your slot in minutes.'),
        services=[
            {'title':'Hair','icon':'scissors','items':[
                {'name':'Haircut & styling','price':'₹350'},
                {'name':'Hair spa','price':'₹900','tag':'Most Booked'},
                {'name':'Blow-dry','price':'₹400'},
                {'name':'Global hair colour','price':'from ₹2,500'},
                {'name':'Keratin treatment','price':'from ₹4,500'}]},
            {'title':'Skin','icon':'spark','items':[
                {'name':'Clean-up','price':'₹600'},
                {'name':'Fruit facial','price':'₹900'},
                {'name':'D-tan pack','price':'₹500'},
                {'name':'Hydra facial','price':'from ₹2,999','tag':'Trending'}]},
            {'title':'Nails & waxing','icon':'heart','items':[
                {'name':'Manicure','price':'₹500'},
                {'name':'Pedicure','price':'₹700'},
                {'name':'Gel polish','price':'₹700'},
                {'name':'Nail art','price':'from ₹999'},
                {'name':'Full arms waxing','price':'₹350'}]},
            {'title':'Makeup & bridal','icon':'user','items':[
                {'name':'Party makeup','price':'₹2,500'},
                {'name':'Saree draping','price':'₹500'},
                {'name':'Bridal makeup','price':'from ₹12,000','tag':'Book early','note':'Trial session on request'}]}],
        why=[
            {'icon':'shield','title':'Clean and hygienic','text':'Fresh towels for every client and tools cleaned after each use.'},
            {'icon':'user','title':'Trained stylists','text':'Our team keeps learning new cuts, colours and skin care methods.'},
            {'icon':'rupee','title':'Clear prices','text':'All prices are on this page. No surprise add-ons at the counter.'},
            {'icon':'home','title':'Home service','text':'Busy day? We come to you for makeup, waxing and more.'}],
        stats=[{'n':8,'suffix':'+','label':'Years in Margao'},{'n':4.8,'decimals':1,'label':'Google rating'},{'n':164,'label':'Google reviews'}],
        gallery=[{'label':'Styling chairs','icon':'scissors','img':''},{'label':'Facial room','icon':'spark','img':''},{'label':'Nail bar','icon':'heart','img':''},
                 {'label':'Bridal looks','icon':'user','img':''},{'label':'Waiting lounge','icon':'home','img':''}],
        tileColors=[['#f2a9bb','#c2416b'],['#c9a14a','#7a2a45'],['#fbd6dc','#e0517f'],['#4a1426','#c2416b'],['#f3cf7a','#c2416b']],
        testimonials=[
            {'name':'Sneha F.','meta':'Hair spa','stars':5,'text':'So relaxing, and my hair felt soft for days. Booking on WhatsApp was super quick.'},
            {'name':'Ankita P.','meta':'Bridal makeup','stars':5,'text':'They did a trial first and listened to exactly what I wanted. Everyone asked who did my makeup.'},
            {'name':'Maria D.','meta':'Gel nails','stars':5,'text':'Neat work and a very clean salon. The price was the same as on their list.'},
            {'name':'Pooja N.','meta':'Home service','stars':5,'text':'They came home for my waxing and facial before a family function. On time and professional.'}],
        about=dict(title='Hi, I am Rosa', initials='R', photo='', sign='Rosa, founder & lead stylist', text=[
            'I opened Rosella Beauty Lounge so women in Margao have a calm place to relax and leave feeling their best.',
            'Every service starts with a quick chat about what you want, so the result feels like you.']),
        faq=[
            {'q':'Do I need to book, or can I walk in?','a':'Walk-ins are welcome. Booking on WhatsApp means no waiting, especially on weekends.'},
            {'q':'Do you offer home service?','a':'Yes, for makeup, waxing, facials and more. Message us your area and time.'},
            {'q':'How much is bridal makeup?','a':'Bridal makeup starts at ₹12,000. Message us for packages with trial and draping.'},
            {'q':'What payment modes do you accept?','a':'UPI, cards and cash. For bridal bookings we send a secure Razorpay payment link for the advance.'},
            {'q':'Which products do you use?','a':'We use trusted salon brands. Ask us on WhatsApp if you have a product preference or allergy.'}],
    )))

# ---------------------------------------------------------------- CAFE
SITES.append(dict(
    file='cafe-demo.html',
    title='Saltwind Café | Goan Food & Coffee in Colva, South Goa',
    desc='All-day café in Colva, South Goa. Goan plates, breakfast, coffee and bakes with veg and non-veg marked. Order or book a table on WhatsApp.',
    search='A one-page demo website for a café and restaurant, in sage, terracotta, cream and deep green. Visitors browse the menu with veg and non-veg marks and prices, see offers and reviews, and order on WhatsApp. It looks like a warm café landing page with a coffee cup illustration.',
    themecolor='#1f3d2b', favbg='c8643c', favletter='S',
    fonts='https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700;800&family=Fraunces:opsz,wght@9..144,600;9..144,700&display=swap',
    theme=theme({'p':'#c8643c','pd':'#1f3d2b','s':'#fbf4e8','s2':'#edf2e6','a':'#c8643c','aink':'#ffffff','ac':'#a94b27','a2':'#f0b48f',
                 'ink':'#1d2a22','muted':'#56635a','line':'#dfd4c0','hero':'linear-gradient(150deg,#fbf3e4 0%,#e3ead9 55%,#bccfb5 100%)',
                 'hink':'#1f3d2b','hink2':'#355a42','bl1':'rgba(200,100,60,.32)','bl2':'rgba(31,61,43,.22)','bl3':'rgba(255,255,255,.85)',
                 'ring':'rgba(200,100,60,.5)','fd':"'Fraunces',Georgia,serif",'fb':"'DM Sans',system-ui,sans-serif",'fdw':'700'}),
    svg=CAFE,
    config=dict(
        demoNote='Demo website by Kraft & Co Digital · sample café, sample details',
        name='Saltwind Café',
        logoLetter='S',
        tagline='Order on WhatsApp in 30 seconds. Goan plates, good coffee and fresh bakes near Colva beach.',
        area='Colva, South Goa',
        address='Beach Road, near Colva Church, Colva, Salcete, Goa 403708',
        mapsLink='',
        landmarks=['3 minutes walk from Colva beach', 'Near Colva Church', 'Street parking on Beach Road'],
        phone=PHONE, whatsapp=WA, timeZone='Asia/Kolkata',
        waMessage='Hi, I want to order.',
        waButton='Order on WhatsApp',
        rating=4.6, reviewCount=389,
        hours={str(d):[['08:00','23:00']] for d in range(0,7)},
        hoursShort='Open all 7 days · 8 AM–11 PM',
        ticker=['All-day breakfast', 'Fresh seafood daily', 'Pure veg options marked', 'Happy Hours 4–7 PM', 'Takeaway and table booking', 'UPI and cards accepted'],
        offers=[{'badge':'Happy Hours','text':'20% off coolers, 4–7 PM'},{'badge':'₹299','text':'Breakfast combo with coffee'}],
        labels=dict(
            servicesLabel='our menu', servicesTitle='Made fresh, served warm',
            servicesSub='Tap any dish to order it on WhatsApp. Green mark is veg, red mark is non-veg or egg.',
            rowMessage='Hi, I want to order:',
            priceNote='Prices include taxes. Seafood prices can change with the day\'s catch.',
            whyTitle='Why people stay for one more coffee', galleryTitle='A look inside', reviewsTitle='What guests say',
            reviewsNote='Sample reviews for this demo. Your real Google reviews go here.',
            aboutLabel='from our kitchen', finalTitle='Hungry? Order now.',
            finalSub='Send your order on WhatsApp for takeaway, or ask us to keep a table for you.'),
        services=[
            {'title':'Coffee & coolers','icon':'cup','items':[
                {'name':'Filter coffee','price':'₹80','veg':True},
                {'name':'Cold coffee','price':'₹160','veg':True,'tag':'Bestseller'},
                {'name':'Kokum cooler','price':'₹120','veg':True},
                {'name':'Fresh lime soda','price':'₹90','veg':True}]},
            {'title':'All-day breakfast','icon':'plate','items':[
                {'name':'Masala omelette pav','price':'₹140','veg':False},
                {'name':'Pancakes with honey','price':'₹220','veg':True},
                {'name':'Chorizo pao','price':'₹180','veg':False},
                {'name':'Breakfast combo + coffee','price':'₹299','veg':True,'tag':'Value'}]},
            {'title':'Goan plates','icon':'leaf','items':[
                {'name':'Prawn curry rice','price':'₹380','veg':False,'tag':'Bestseller'},
                {'name':'Fish thali','price':'₹350','veg':False},
                {'name':'Chicken cafreal','price':'₹320','veg':False},
                {'name':'Mushroom xacuti','price':'₹260','veg':True},
                {'name':'Veg thali','price':'₹240','veg':True}]},
            {'title':'Bakes & desserts','icon':'heart','items':[
                {'name':'Bebinca slice','price':'₹150','veg':False,'note':'Contains egg'},
                {'name':'Banana walnut bread','price':'₹120','veg':True},
                {'name':'Serradura','price':'₹180','veg':True}]}],
        why=[
            {'icon':'leaf','title':'Fresh every day','text':'Seafood bought each morning and bread baked in-house.'},
            {'icon':'plate','title':'Veg clearly marked','text':'Every dish shows a veg or non-veg mark, so ordering is easy.'},
            {'icon':'wifi','title':'Free Wi-Fi','text':'Sit back with a coffee and get some work done.'},
            {'icon':'clock','title':'Open 8 AM to 11 PM','text':'Breakfast, lunch, sunset snacks and dinner, every day.'}],
        stats=[{'n':6,'suffix':'+','label':'Years in Colva'},{'n':4.6,'decimals':1,'label':'Google rating'},{'n':389,'label':'Google reviews'}],
        gallery=[{'label':'Sunset seating','icon':'leaf','img':''},{'label':'Prawn curry rice','icon':'plate','img':''},{'label':'Coffee bar','icon':'cup','img':''},
                 {'label':'Fresh bakes','icon':'heart','img':''},{'label':'Garden tables','icon':'home','img':''}],
        tileColors=[['#c8643c','#1f3d2b'],['#9bb79a','#1f3d2b'],['#e07a4d','#a94b27'],['#1f3d2b','#9bb79a'],['#f0b48f','#c8643c']],
        testimonials=[
            {'name':'Aditya R.','meta':'Lunch','stars':5,'text':'Prawn curry rice tasted like home food in Goa. Friendly staff and quick service.'},
            {'name':'Leena M.','meta':'Breakfast','stars':5,'text':'Pancakes and cold coffee after a morning walk on the beach. Perfect start to the day.'},
            {'name':'Sameer K.','meta':'Takeaway','stars':4,'text':'Ordered on WhatsApp and it was ready when I reached. Good portions for the price.'},
            {'name':'Clara F.','meta':'Dinner','stars':5,'text':'Lovely place to sit in the evening. The bebinca is a must.'}],
        about=dict(title='Chef Joaquim\'s kitchen', initials='J', photo='', sign='Joaquim, chef & owner', text=[
            'Saltwind Café started as a small coffee counter near the beach. Today we cook the Goan food our families grew up eating.',
            'Our fish comes from the morning market, our bread is baked here, and every dish is made when you order it.']),
        faq=[
            {'q':'Can I order on WhatsApp for takeaway?','a':'Yes. Send your order and pickup time on WhatsApp and we will have it ready.'},
            {'q':'Do you have pure veg options?','a':'Yes. Every veg dish has a green mark on the menu, and we cook veg dishes separately.'},
            {'q':'Can I book a table?','a':'Yes. Message us the time and number of people, and we keep a table for you.'},
            {'q':'What payment modes do you accept?','a':'UPI, cards and cash. For large group or party orders, we send a secure Razorpay payment link for the advance.'},
            {'q':'Do you deliver?','a':'We deliver nearby in Colva. Message your address on WhatsApp to check.'}],
    )))

for s in SITES:
    html = (T.replace('{{CONFIG}}', json.dumps(s['config'], ensure_ascii=False, indent=2))
             .replace('{{TITLE}}', s['title']).replace('{{DESC}}', s['desc']).replace('{{SEARCH}}', s['search'])
             .replace('{{THEMECOLOR}}', s['themecolor']).replace('{{FAVBG}}', s['favbg']).replace('{{FAVLETTER}}', s['favletter'])
             .replace('{{FONTS}}', s['fonts']).replace('{{THEME}}', s['theme']).replace('{{HERO_SVG}}', s['svg']))
    assert '{{' not in html, s['file']
    open(OUT + s['file'], 'w').write(html)
    print('wrote', s['file'], len(html))
