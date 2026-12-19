# Builds personalised demos for the next 4 dental clinics on the target list
# from the dental demo. Run: python3 make_clinic_demos.py
# Facts from each clinic's Google listing (checked 19 Dec 2026): name, address,
# phone, hours, rating, review count, services named on the listing.
# Prices are SAMPLE prices: Google shows none. Reviews are SAMPLE reviews.
import json, re, os

BASE = '/mnt/project-files/kraft-co-digital/demos/'
SRC = BASE + 'dental-clinic-demo.html'
TEMPLATE = open(SRC, encoding='utf-8').read()


def maps(q, pid):
    from urllib.parse import quote
    return 'https://www.google.com/maps/search/?api=1&query=' + quote(q) + '&query_place_id=' + pid


def week(slots_by_day):
    return {str(d): s for d, s in slots_by_day.items() if s}


def sample_reviews(items):
    return [{'name': 'Sample patient', 'meta': m, 'stars': 5, 'text': t} for m, t in items]


CHECK = {'title': 'Check-up & cleaning', 'icon': 'tooth', 'items': [
    {'name': 'Consultation & check-up', 'price': '₹300'},
    {'name': 'Scaling & polishing', 'price': '₹1,200', 'tag': 'Most Booked'},
    {'name': 'Digital X-ray (single)', 'price': '₹250'},
    {'name': 'Tooth extraction', 'price': 'from ₹800'}]}
RCT = {'title': 'Root canal & fillings', 'icon': 'shield', 'items': [
    {'name': 'Root canal treatment', 'price': 'from ₹4,500', 'tag': 'Popular'},
    {'name': 'Tooth-coloured filling', 'price': 'from ₹1,000'},
    {'name': 'Metal-ceramic crown', 'price': 'from ₹5,000'},
    {'name': 'Zirconia crown', 'price': 'from ₹9,000'}]}
IMPLANT = {'title': 'Implants & missing teeth', 'icon': 'heart', 'items': [
    {'name': 'Implant consultation', 'price': '₹500'},
    {'name': 'Dental implant', 'price': 'from ₹25,000', 'tag': 'Most Asked', 'note': 'Fixed replacement for a missing tooth'},
    {'name': 'Bridge', 'price': 'from ₹12,000'},
    {'name': 'Dentures', 'price': 'from ₹8,000'}]}
SMILE = {'title': 'Smile & aligners', 'icon': 'spark', 'items': [
    {'name': 'Teeth whitening', 'price': 'from ₹6,000'},
    {'name': 'Braces consultation', 'price': '₹500'},
    {'name': 'Metal braces', 'price': 'from ₹30,000'},
    {'name': 'Clear aligners', 'price': 'from ₹55,000'}]}

PRICE_NOTE = 'Sample prices for this demo. The clinic sets its real prices, and your exact cost is told to you before treatment.'

CLINICS = {
    'oraspace': dict(
        name='Oraspace Dental Care and Implant Centre', short='Oraspace Dental Care', letter='O',
        area='Gogol, Margao', town='Margao',
        address='Shop no. 4, Kalaashray Building, Margao–Curtorim–Macasana Road, Sonsodo, Gogol, Margao, Goa 403720',
        maps=maps('Oraspace Dental Care and Implant Centre', 'ChIJA1PbvO-xvzsRTR1KCtYc4zU'),
        landmarks=['Kalaashray Building, shop no. 4', 'On the Margao–Curtorim road, Gogol', 'Free street parking and on-site parking'],
        phone='+91 74107 79097', wa='917410779097',
        rating=4.9, reviews=383,
        hours=week({d: [['09:30', '19:30']] for d in range(7)}),
        hoursShort='Open all 7 days · 9:30 AM–7:30 PM',
        tagline='Book your dental visit in 30 seconds on WhatsApp. Implants, emergency dental care and everyday treatment in Gogol, Margao, open all 7 days.',
        ticker=['Dental implants', 'Emergency dental care', 'Open all 7 days', '9:30 AM to 7:30 PM, Sundays too',
                'Parking available', 'Google Pay accepted', 'Book on WhatsApp in 30 seconds'],
        offers=[{'badge': '4.9★', 'text': 'Rated by 383 patients on Google'},
                {'badge': '7 days', 'text': 'Open every day, Sundays included'}],
        services=[CHECK, IMPLANT, RCT, SMILE],
        why=[
            {'icon': 'heart', 'title': 'Rated 4.9 by 383 patients', 'text': 'One of the most reviewed dental clinics in Margao on Google.'},
            {'icon': 'spark', 'title': 'Implant centre', 'text': 'Dental implants for missing teeth, with the full plan explained after a proper check-up.'},
            {'icon': 'shield', 'title': 'Emergency dental care', 'text': 'Tooth pain or a broken tooth? Message us and we will find you the earliest slot.'},
            {'icon': 'clock', 'title': 'Open every day', 'text': 'Open 9:30 AM to 7:30 PM, all 7 days, so you can come on a Sunday too.'}],
        days=7,
        reviewsList=[('Implant', 'The doctor explained every step of the implant before we started.'),
                     ('Emergency visit', 'Had bad tooth pain on a Sunday. They saw me the same day.'),
                     ('Cleaning', 'Clean clinic, friendly team, and booking on WhatsApp was quick.'),
                     ('Root canal', 'Clear about the cost before treatment. No pushing.')],
        about=dict(title='Meet your dentist', initials='OS', sign="Doctor's name and degree go here", text=[
            'Oraspace Dental Care and Implant Centre in Gogol looks after families across Margao, from first check-ups to implants.',
            'We aim to make every visit comfortable, and every treatment starts with a clear explanation of your options.']),
        payment='Google Pay is accepted at the clinic. For bigger treatments like implants, we can send a secure payment link.',
        faqExtra={'q': 'Do you handle dental emergencies?', 'a': 'Yes. Message us on WhatsApp with what happened and we will give you the earliest free slot.'},
        whereAns='Shop no. 4, Kalaashray Building, on the Margao–Curtorim road in Gogol. Street parking and on-site parking are available.',
        searchColor='teal, navy and soft aqua',
        desc='Dental clinic and implant centre in Gogol, Margao. Implants, emergency dental care, root canals and check-ups. Open all 7 days. Book on WhatsApp in 30 seconds.'),

    'all-smiles': dict(
        name='All Smiles Dental Clinic & X-ray Centre', short='All Smiles Dental Clinic', letter='A',
        area='Old Market, Margao', town='Margao',
        address='Shop no. AF-3/6, Blessing Pioneer Complex, above Domino\u2019s Pizza, Old Market, Margao, Goa 403601',
        maps=maps('Dr Kiara Almeida All Smiles Dental Clinic', 'ChIJp14wpSmzvzsR57GRxOSUhzE'),
        landmarks=['Above Domino\u2019s Pizza, Old Market', 'Blessing Pioneer Complex', 'Shop no. AF-3/6'],
        phone='+91 95459 26572', wa='919545926572',
        rating=4.9, reviews=260,
        hours=week({d: [['10:00', '19:00']] for d in range(1, 7)}),
        hoursShort='Mon–Sat 10 AM–7 PM · Sunday closed',
        tagline="Dr. Kiara Almeida's multi-speciality dental clinic with an X-ray centre in Old Market, Margao. Book your visit on WhatsApp in 30 seconds.",
        ticker=['Multi-speciality dental care', 'In-house X-ray centre', 'Gentle extractions', 'Root canals and crowns',
                'Cards, Google Pay and tap-to-pay', 'Book on WhatsApp in 30 seconds'],
        offers=[{'badge': '4.9★', 'text': 'Rated by 260 patients on Google'},
                {'badge': 'X-ray', 'text': 'X-ray done in the same clinic'}],
        services=[CHECK, RCT, IMPLANT, SMILE],
        why=[
            {'icon': 'heart', 'title': 'Rated 4.9 by patients', 'text': '260 Google reviews for Dr. Kiara Almeida and the team.'},
            {'icon': 'spark', 'title': 'X-ray in the same clinic', 'text': 'No running to another centre. Your X-ray is taken right here before treatment.'},
            {'icon': 'shield', 'title': 'Multi-speciality care', 'text': 'Check-ups, root canals, extractions, crowns and more under one roof.'},
            {'icon': 'clock', 'title': 'Easy to find', 'text': 'Right above Domino\u2019s in Old Market, open Monday to Saturday.'}],
        days=6,
        reviewsList=[('Extraction', 'I was scared, but the extraction was gentle and quick.'),
                     ('X-ray and check-up', 'X-ray was done in the same clinic. Saved me a trip.'),
                     ('Root canal', 'Doctor explained everything calmly before starting.'),
                     ('Cleaning', 'Friendly staff and easy booking on WhatsApp.')],
        about=dict(title='Meet Dr. Kiara Almeida', initials='KA', sign='Dr. Kiara Almeida, BDS', text=[
            'All Smiles is a multi-speciality dental clinic and X-ray centre in Old Market, Margao, led by Dr. Kiara Almeida.',
            'Every visit starts with a proper check-up and a simple explanation of your options, so you can decide with no pressure.']),
        payment='Debit cards, Google Pay and phone tap-to-pay are accepted at the clinic.',
        faqExtra={'q': 'Do you take X-rays at the clinic?', 'a': 'Yes. We have an X-ray centre in the clinic, so your X-ray is done on the same visit.'},
        whereAns='Shop no. AF-3/6, Blessing Pioneer Complex, right above Domino\u2019s Pizza in Old Market, Margao.',
        searchColor='teal, navy and soft aqua',
        desc="Dr. Kiara Almeida's multi-speciality dental clinic and X-ray centre in Old Market, Margao. Check-ups, root canals, extractions and crowns. Book on WhatsApp in 30 seconds."),

    'dr-shetye': dict(
        name="Dr Shetye's Dental and Face Clinic", short="Dr Shetye's Clinic", letter='S',
        area='Vaddem, Vasco', town='Vasco',
        address='Flat no. 104, 1st floor, Rose Mathias Building, FL Gomes Road, above Raymond Hardware, Vaddem, Vasco da Gama, Goa 403802',
        maps=maps("Dr Shetye's Dental and Face Clinic", 'ChIJIWGQauPHvzsRrTCbYlML4JA'),
        landmarks=['Above Raymond Hardware, FL Gomes Road', 'Rose Mathias Building, 1st floor', 'Free street parking nearby'],
        phone='+91 77410 89471', wa='917741089471',
        rating=5.0, reviews=181,
        hours=week({**{d: [['09:00', '13:00'], ['16:00', '20:00']] for d in range(1, 6)},
                    6: [['09:00', '13:00'], ['16:00', '19:00']]}),
        hoursShort='Mon–Fri 9 AM–1 PM, 4–8 PM · Sat 9 AM–1 PM, 4–7 PM',
        tagline='Dental care and skin care under one roof in Vaddem, Vasco. Implants, whitening, aligners, kids dentistry and skin treatments. Book on WhatsApp in 30 seconds.',
        ticker=['Dental implants', 'Laser teeth whitening', 'Clear aligners', 'Kids dental care',
                'HydraFacial and skin care', 'Women-owned clinic', 'Book on WhatsApp in 30 seconds'],
        offers=[{'badge': '5.0★', 'text': 'Rated by 181 patients on Google'},
                {'badge': '2 in 1', 'text': 'Teeth and skin care in one clinic'}],
        services=[
            CHECK,
            {'title': 'Implants & dentures', 'icon': 'heart', 'items': [
                {'name': 'Implant consultation', 'price': '₹500'},
                {'name': 'Dental implant', 'price': 'from ₹25,000', 'tag': 'Most Asked'},
                {'name': 'Complete dentures', 'price': 'from ₹12,000'},
                {'name': 'Root canal treatment', 'price': 'from ₹4,500'}]},
            {'title': 'Smile care', 'icon': 'spark', 'items': [
                {'name': 'Laser teeth whitening', 'price': 'from ₹8,000', 'tag': 'Popular'},
                {'name': 'Clear aligners', 'price': 'from ₹55,000'},
                {'name': 'Kids check-up', 'price': '₹300'},
                {'name': 'Kids fluoride / sealant', 'price': 'from ₹800'}]},
            {'title': 'Skin & face', 'icon': 'leaf', 'items': [
                {'name': 'Skin consultation', 'price': '₹500'},
                {'name': 'HydraFacial', 'price': 'from ₹3,500', 'tag': 'Most Booked'},
                {'name': 'Acne scar treatment (MNRF)', 'price': 'from ₹4,000 / session'},
                {'name': 'PRP for hair or skin', 'price': 'from ₹5,000 / session'}]}],
        why=[
            {'icon': 'heart', 'title': 'Rated 5.0 by patients', 'text': '181 Google reviews and a full 5-star rating.'},
            {'icon': 'spark', 'title': 'Teeth and skin together', 'text': 'Dental care and skin and hair treatments in one clinic, so one visit can cover both.'},
            {'icon': 'shield', 'title': 'Specialty-based care', 'text': 'Implants, whitening, aligners and dentures, with the plan explained before treatment.'},
            {'icon': 'user', 'title': 'Kids are welcome', 'text': 'Gentle dental care for children, from first check-ups onwards.'}],
        days=6,
        reviewsList=[('Teeth whitening', 'The whole process was explained clearly before starting.'),
                     ('Kids check-up', 'My child was comfortable the whole time.'),
                     ('HydraFacial', 'Nice to get skin care in the same clinic.'),
                     ('Implant', 'Clear about the cost and steps. No pushing.')],
        about=dict(title='Meet your doctor', initials='DS', sign="Dr. Shetye · full name and degree go here", text=[
            "Dr Shetye's Dental and Face Clinic in Vaddem is a women-owned clinic offering specialty dental care and skin and hair treatments under one roof.",
            'Every visit starts with a proper consultation and a simple explanation of your options, so you can decide with no pressure.']),
        payment='Ask us on WhatsApp about payment modes. For bigger treatments, we can send a secure payment link.',
        faqExtra={'q': 'Do you also do skin treatments?', 'a': 'Yes. We offer HydraFacial, acne and scar treatments, PRP and more. Book a skin consultation on WhatsApp.'},
        whereAns='Flat no. 104, 1st floor, Rose Mathias Building, FL Gomes Road, above Raymond Hardware in Vaddem, Vasco.',
        searchColor='teal, navy and soft aqua',
        desc="Dental and face clinic in Vaddem, Vasco. Implants, laser whitening, aligners, kids dental care and skin treatments. Book on WhatsApp in 30 seconds."),

    'brilliance': dict(
        name='Brilliance Dental Clinic', short='Brilliance Dental Clinic', letter='B',
        area='Borda, Margao', town='Margao',
        address='Nupur Vastu, BG7, St Joaquim Road, Swami Vivekanand Society, Borda, Margao, Goa 403601',
        maps=maps('Brilliance Dental Clinic Dr Merlin Menezes', 'ChIJpQ0MHtezvzsRBnvbmvPb6fE'),
        landmarks=['Nupur Vastu building, BG7', 'St Joaquim Road, Borda', 'Swami Vivekanand Society'],
        phone='+91 99231 93525', wa='919923193525',
        rating=4.9, reviews=167,
        hours=week({d: [['09:30', '19:00']] for d in range(1, 7)}),
        hoursShort='Mon–Sat 9:30 AM–7 PM · Sunday closed',
        tagline="Dr. Merlin Menezes's dental clinic in Borda, Margao. Root canals, extractions and caring everyday treatment. Book your visit on WhatsApp in 30 seconds.",
        ticker=['Root canal treatment', 'Tooth extractions', 'Check-ups and cleaning', 'Open Monday to Saturday',
                'Rated 4.9 on Google', 'Book on WhatsApp in 30 seconds'],
        offers=[{'badge': '4.9★', 'text': 'Rated by 167 patients on Google'},
                {'badge': 'Mon–Sat', 'text': 'Open 9:30 AM to 7 PM'}],
        services=[CHECK, RCT, IMPLANT, SMILE],
        why=[
            {'icon': 'heart', 'title': 'Rated 4.9 by patients', 'text': '167 Google reviews for Dr. Merlin Menezes and the team.'},
            {'icon': 'shield', 'title': 'Root canal care', 'text': 'Root canal treatment done step by step, with the plan explained before it starts.'},
            {'icon': 'tooth', 'title': 'Extractions', 'text': 'Careful tooth extractions, with clear advice on care afterwards.'},
            {'icon': 'clock', 'title': 'Open all day', 'text': 'Open 9:30 AM to 7 PM, Monday to Saturday, in Borda.'}],
        days=6,
        reviewsList=[('Root canal', 'The doctor explained everything before starting. I felt calm.'),
                     ('Extraction', 'Quick and careful. Good advice for after.'),
                     ('Check-up', 'Clean clinic and friendly staff.'),
                     ('Filling', 'Clear about the cost before treatment. No pushing.')],
        about=dict(title='Meet Dr. Merlin Menezes', initials='MM', sign='Dr. Merlin Menezes · degree goes here', text=[
            'Brilliance Dental Clinic in Borda looks after families across Margao, led by Dr. Merlin Menezes.',
            'Every visit starts with a proper check-up and a simple explanation of your options, so you can decide with no pressure.']),
        payment='Ask us on WhatsApp about payment modes. For bigger treatments, we can send a secure payment link.',
        faqExtra={'q': 'Do you do root canal treatment?', 'a': 'Yes. Book a check-up on WhatsApp. The doctor checks the tooth and explains the plan and cost first.'},
        whereAns='Nupur Vastu, BG7, St Joaquim Road, Swami Vivekanand Society, Borda, Margao.',
        searchColor='teal, navy and soft aqua',
        desc="Dr. Merlin Menezes's dental clinic in Borda, Margao. Root canals, extractions, fillings and check-ups. Open Mon–Sat. Book on WhatsApp in 30 seconds."),
}


def build(slug, c):
    html = TEMPLATE
    m = re.search(r'const CONFIG = (\{.*?\n\});', html, re.S)
    cfg = json.loads(m.group(1))
    gallery = [dict(g) for g in cfg['gallery']]
    if slug == 'dr-shetye':
        gallery[3] = {'label': 'Skin & face room', 'icon': 'leaf', 'img': ''}
    if slug == 'all-smiles':
        gallery[4] = {'label': 'X-ray centre', 'icon': 'spark', 'img': ''}
    cfg.update(
        demoNote='Demo made for ' + c['short'] + ' by Kraft & Co Digital · sample prices',
        name=c['name'], logoLetter=c['letter'], tagline=c['tagline'], area=c['area'],
        address=c['address'], mapsLink=c['maps'], landmarks=c['landmarks'],
        phone=c['phone'], whatsapp=c['wa'],
        waMessage='Hi ' + c['short'] + ', I want a dental appointment.',
        rating=c['rating'], reviewCount=c['reviews'], hours=c['hours'], hoursShort=c['hoursShort'],
        ticker=c['ticker'], offers=c['offers'], services=c['services'], why=c['why'],
        stats=[{'n': c['rating'], 'decimals': 1, 'label': 'Google rating'},
               {'n': c['reviews'], 'label': 'Google reviews'},
               {'n': c['days'], 'label': 'Days open a week'}],
        gallery=gallery,
        testimonials=sample_reviews(c['reviewsList']),
        about=dict(c['about'], photo=''),
        faq=[
            {'q': 'How do I book an appointment?', 'a': 'Tap any WhatsApp button, send your name and a time that suits you, and we reply with the next free slot.'},
            {'q': 'What are your timings?', 'a': c['hoursShort'].replace(' · ', '. ') + '.'},
            c['faqExtra'],
            {'q': 'How much does treatment cost?', 'a': 'The doctor tells you the full plan and price after a check-up, before any treatment starts.'},
            {'q': 'What payment modes do you accept?', 'a': c['payment']},
            {'q': 'Where exactly is the clinic?', 'a': c['whereAns']}],
    )
    cfg['labels'].update(
        servicesSub='Tap any treatment to ask about it on WhatsApp. The doctor confirms the final plan and price after a check-up.',
        priceNote=PRICE_NOTE,
        reviewsNote='Sample reviews for this demo. Your real Google reviews go here.',
        finalTitle='Ready to book your visit?',
        finalSub='Send us a message and we will reply with the next free slot.')
    new = 'const CONFIG = ' + json.dumps(cfg, ensure_ascii=False, indent=2) + ';'
    html = html[:m.start()] + new + html[m.end():]

    title = c['name'] + ' | Dentist in ' + c['area']
    search = ('A one-page demo website made for ' + c['name'] + ' in ' + c['area'] + ', in ' + c['searchColor'] + '. '
              'Visitors see treatments with sample prices, timings, reviews and FAQs, and book on WhatsApp.')
    import html as H
    title_e, desc_e, search_e = H.escape(title), H.escape(c['desc']), H.escape(search)
    html = re.sub(r'<title>.*?</title>', lambda _: '<title>' + title_e + '</title>', html, count=1)
    html = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda mm: mm.group(1) + title_e, html, count=1)
    html = re.sub(r'(<meta name="description" content=")[^"]*', lambda mm: mm.group(1) + desc_e, html, count=1)
    html = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda mm: mm.group(1) + desc_e, html, count=1)
    html = re.sub(r'(<meta name="claude:search" content=")[^"]*', lambda mm: mm.group(1) + search_e, html, count=1)
    html = html.replace('%3ET%3C/text%3E', '%3E' + c['letter'] + '%3C/text%3E')
    assert 'Tidewater' not in html and 'Ananya' not in html, 'old demo text left in ' + slug
    out_dir = BASE + slug + '/'
    os.makedirs(out_dir, exist_ok=True)
    open(out_dir + 'index.html', 'w', encoding='utf-8').write(html)
    print('wrote', out_dir + 'index.html', len(html))


for slug, c in CLINICS.items():
    build(slug, c)
