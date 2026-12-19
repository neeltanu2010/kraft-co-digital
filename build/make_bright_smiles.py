# Builds the personalised demo for Bright Smiles Dental Clinic (Kajubagh, Karwar)
# from the dental demo. Run: python3 make_bright_smiles.py
# Facts from its Google listing (checked 19 Dec 2026): name, address, phone, hours,
# 4.9 rating from 126 reviews, root canals and braces mentioned by reviewers,
# tap-to-pay accepted. Prices are SAMPLE prices: Google shows none.
import json, re, os

BASE = '/mnt/project-files/kraft-co-digital/demos/'
SRC = BASE + 'dental-clinic-demo.html'
OUT_DIR = BASE + 'bright-smiles/'
OUT = OUT_DIR + 'index.html'

html = open(SRC, encoding='utf-8').read()
m = re.search(r'const CONFIG = (\{.*?\n\});', html, re.S)
cfg = json.loads(m.group(1)[:-1] if m.group(1).endswith(';') else m.group(1))

H = [['10:00', '13:00'], ['16:30', '20:00']]
cfg.update(
    demoNote='Demo made for Bright Smiles Dental Clinic by Kraft & Co Digital · sample prices',
    name='Bright Smiles Dental Clinic',
    logoLetter='B',
    tagline='Book your dental visit in 30 seconds on WhatsApp. Root canals, braces and caring treatment in Kajubagh.',
    area='Kajubagh, Karwar',
    address="Shop no. 106, 1st floor, Majestic Building (Dr. Keerthi's Hospital), opposite Sanket Canteen, Kajubagh, K.H.B. Colony, Karwar, Karnataka 581301",
    mapsLink='https://www.google.com/maps/search/?api=1&query=Bright%20Smiles%20Dental%20Clinic%20Karwar&query_place_id=ChIJJYp0ziZhvjsRmuy2ZvAlRO4',
    landmarks=['Opposite Sanket Canteen, Kajubagh', "Inside Majestic Building, Dr. Keerthi's Hospital", '1st floor, shop no. 106'],
    phone='+91 86602 87877',
    whatsapp='918660287877',
    waMessage='Hi Bright Smiles, I want a dental appointment.',
    rating=4.9, reviewCount=126,
    hours={**{str(d): H for d in range(1, 7)}, '0': [['17:00', '19:00']]},
    hoursShort='Mon–Sat 10 AM–1 PM, 4:30–8 PM · Sun 5–7 PM',
    ticker=['Root canal treatment', 'Braces and orthodontics', 'Evening slots till 8 PM', 'Open Sunday evenings 5–7 PM',
            'Phone tap-to-pay accepted', 'Book on WhatsApp in 30 seconds'],
    offers=[{'badge': '4.9★', 'text': 'Rated by 126 patients on Google'},
            {'badge': 'Sunday', 'text': 'Open 5–7 PM for busy weeks'}],
    services=[
        {'title': 'Check-up & cleaning', 'icon': 'tooth', 'items': [
            {'name': 'Consultation & check-up', 'price': '₹300'},
            {'name': 'Scaling & polishing', 'price': '₹1,200', 'tag': 'Most Booked'},
            {'name': 'Digital X-ray (single)', 'price': '₹250'},
            {'name': 'Tooth extraction', 'price': 'from ₹800'}]},
        {'title': 'Root canal & fillings', 'icon': 'shield', 'items': [
            {'name': 'Root canal treatment', 'price': 'from ₹4,500', 'tag': 'Popular'},
            {'name': 'Tooth-coloured filling', 'price': 'from ₹1,000'},
            {'name': 'Metal-ceramic crown', 'price': 'from ₹5,000'},
            {'name': 'Zirconia crown', 'price': 'from ₹9,000'}]},
        {'title': 'Braces & aligners', 'icon': 'spark', 'items': [
            {'name': 'Braces consultation', 'price': '₹500'},
            {'name': 'Metal braces', 'price': 'from ₹30,000', 'tag': 'Most Asked'},
            {'name': 'Ceramic braces', 'price': 'from ₹40,000'},
            {'name': 'Clear aligners', 'price': 'from ₹55,000'}]},
        {'title': 'Missing teeth', 'icon': 'heart', 'items': [
            {'name': 'Implant consultation', 'price': '₹500'},
            {'name': 'Dental implant', 'price': 'from ₹25,000', 'note': 'Fixed replacement for a missing tooth'},
            {'name': 'Bridge', 'price': 'from ₹12,000'},
            {'name': 'Dentures', 'price': 'from ₹8,000'}]}],
    why=[
        {'icon': 'heart', 'title': 'Rated 4.9 by patients', 'text': '126 Google reviews. Patients often mention a caring dentist who explains each step.'},
        {'icon': 'spark', 'title': 'Braces care', 'text': 'Braces and orthodontic treatment in Karwar, with check-ups through your whole treatment.'},
        {'icon': 'shield', 'title': 'Root canal care', 'text': 'Root canal treatment done step by step, with the plan explained before it starts.'},
        {'icon': 'clock', 'title': 'Evening and Sunday slots', 'text': 'Open till 8 PM on weekdays and 5–7 PM on Sundays, so you can come after work or school.'}],
    stats=[{'n': 4.9, 'decimals': 1, 'label': 'Google rating'}, {'n': 126, 'label': 'Google reviews'}, {'n': 7, 'label': 'Days open a week'}],
    testimonials=[
        {'name': 'Sample patient', 'meta': 'Root canal treatment', 'stars': 5, 'text': 'The doctor explained everything before starting. I felt calm the whole time.'},
        {'name': 'Sample patient', 'meta': 'Braces', 'stars': 5, 'text': 'Regular check-ups were easy to book after school hours.'},
        {'name': 'Sample patient', 'meta': 'Check-up', 'stars': 5, 'text': 'Clean clinic, friendly staff, and booking on WhatsApp took one minute.'},
        {'name': 'Sample patient', 'meta': 'Extraction', 'stars': 5, 'text': 'Clear about the options and the cost. No pushing.'}],
    about=dict(title='Meet your dentist', initials='BS', photo='', sign="Doctor's name and degree go here", text=[
        'Bright Smiles Dental Clinic in Kajubagh looks after families across Karwar, from first check-ups to braces and root canals.',
        'Every visit starts with a proper check-up and a simple explanation of your options, so you can decide with no pressure.']),
    faq=[
        {'q': 'How do I book an appointment?', 'a': 'Tap any WhatsApp button, send your name and a time that suits you, and we reply with the next free slot.'},
        {'q': 'What are your timings?', 'a': 'Monday to Saturday 10 AM to 1 PM and 4:30 PM to 8 PM. Sunday 5 PM to 7 PM.'},
        {'q': 'Do you do braces?', 'a': 'Yes. Book a braces consultation on WhatsApp. The doctor checks your teeth and explains the options and cost.'},
        {'q': 'How much does treatment cost?', 'a': 'The doctor tells you the full plan and price after a check-up, before any treatment starts.'},
        {'q': 'What payment modes do you accept?', 'a': 'Phone tap-to-pay is accepted at the clinic. For bigger treatments like braces, we can send a secure Razorpay payment link.'},
        {'q': 'Where exactly is the clinic?', 'a': "On the 1st floor of Majestic Building (Dr. Keerthi's Hospital), shop no. 106, opposite Sanket Canteen in Kajubagh."}],
)
L = cfg['labels']
L.update(
    servicesSub='Tap any treatment to ask about it on WhatsApp. The doctor confirms the final plan and price after a check-up.',
    priceNote='Sample prices for this demo. The clinic sets its real prices, and your exact cost is told to you before treatment.',
    reviewsNote='Sample reviews for this demo. Your real Google reviews go here.',
    finalTitle='Ready to book your visit?',
    finalSub='Send us a message and we will reply with the next free slot.')

new = 'const CONFIG = ' + json.dumps(cfg, ensure_ascii=False, indent=2) + ';'
html = html[:m.start()] + new + html[m.end():]

TITLE = 'Bright Smiles Dental Clinic | Dentist in Kajubagh, Karwar'
DESC = ('Dental clinic in Kajubagh, Karwar. Root canals, braces, extractions and check-ups. '
        'Open Mon–Sat and Sunday evenings. Book on WhatsApp in 30 seconds.')
SEARCH = ('A one-page demo website made for Bright Smiles Dental Clinic in Kajubagh, Karwar, in teal, navy and soft aqua. '
          'Visitors see treatments with sample prices, timings, reviews and FAQs, and book on WhatsApp.')
html = re.sub(r'<title>.*?</title>', '<title>' + TITLE + '</title>', html, count=1)
html = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + TITLE, html, count=1)
html = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + DESC, html, count=1)
html = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + DESC, html, count=1)
html = re.sub(r'(<meta name="claude:search" content=")[^"]*', r'\g<1>' + SEARCH, html, count=1)
html = html.replace("%3ET%3C/text%3E", "%3EB%3C/text%3E")
assert 'Tidewater' not in html and 'Ananya' not in html, 'old demo text left'

os.makedirs(OUT_DIR, exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(html)
print('wrote', OUT, len(html))
