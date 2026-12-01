"""Tap-to-explain (user request, Dec 2026, "popups of unique terminology, such as in The Sidereal Oracle"): small
buttons beside each part of the screen; each opens a short explanation of one term or name.

Two kinds of entry:
  * TERMS below: the app's own ideas and Dee's technical words (Heptarchic day, the six watches, Aethyrs...), in the
    app's own words, with the source pages the app's tables already cite (Peterson, John Dee's Five Books of Mystery;
    James, The Enochian Evocation of Dr John Dee).
  * glossary_names.csv: one row per angelic name the app shows (the 7 Kings and their Princes, Carmara and Hagonel,
    the 12 zodiac Kings, the 91 Governors of the Parts of the Earth, the 30 Aethyrs, the 21 letters). Each was looked
    up in D. C. Laycock, The Complete Enochian Dictionary (rev. ed. 1994, Weiser 2001) and is cited by its page. The
    text is the app's own wording; nothing is copied from the book. Where Laycock disagrees with the app's sources
    (Butmono's planet; the compass points of eight zodiac Kings) the entry says so, and the app keeps its sources.
    The table can be edited in Excel like the other CSV files (keep the key column as it is).

Each term is explained once per page (as in The Sidereal Oracle): app.py calls new_page() at the start of every run.
"""
import inspect
import os

import pandas as pd
import streamlit as st

HERE = os.path.dirname(os.path.abspath(__file__))
LAYCOCK = 'Laycock, *The Complete Enochian Dictionary*'
PETERSON = "Peterson, *John Dee's Five Books of Mystery*"
HMX = 'Dee, *De Heptarchia Mystica*'
JAMES = 'James, *The Enochian Evocation of Dr John Dee*'

# key: (title, text, source)
TERMS = {
    'heptarchy': ('Heptarchia (the Heptarchy)',
                  "Dee's system of seven angelic Kings and seven Princes, one pair for each day of the week, received "
                  'through Edward Kelley in 1582. Each pair governs its day; under them serve 42 ministers.',
                  f'{PETERSON}, Book 4 (PDF pp157-164)'),
    'hept_day': ('Heptarchic day',
                 'The day of one King and his Prince. Dee was never told when it begins; the app starts it at local '
                 'sunrise (worked out from NASA JPL data for your place and elevation), with local midnight as an '
                 'option in the sidebar.',
                 f'{PETERSON}, PDF p160 and p260 (app rule: sunrise)'),
    'king_prince': ('King and Prince',
                    'The two angels who govern a Heptarchic day: the Compendium says the King and Prince govern for '
                    'the whole day. The '
                    "King's planet is the planet of the weekday (Sun for Sunday, Moon for Monday, and so on).",
                    f'Dee, Compendium Heptarchiae Mysticae; {PETERSON}, Book 4 (PDF pp157-164)'),
    'realm': ('Realm',
              "What the day's King rules over, as he describes himself to Dee (for Sunday: wisdom, science and true "
              'nobility). The plain-English version is the app\'s own paraphrase.',
              f'{PETERSON}, Book 4'),
    'watches': ('The six parts (watches) of the day',
                '"The rest according to the six parts of the day": the time from one sunrise to the next is divided '
                'into six equal parts, so their length changes with the season. Each part has its own row of the '
                "King's ministers: seven letters, read by James as seven names.",
                f'{PETERSON}, PDF p160; Dee, Compendium Heptarchiae Mysticae'),
    'ministers': ('Ministers (the 42)',
                  "Each King has 42 ministers, written by Dee as letters in six rows of seven, one row for each "
                  "part of the day (and six more for the whole of Sunday). Each letter stands for one angel; Carmara "
                  "also says the ministers are six, whose names have seven letters each, and Dee could not reconcile "
                  "the two reckonings.",
                  f'{JAMES}, App. A, Table of the 42 Ministers (PDF p194); {HMX} ch. 3 (f. 37r), ch. 4'),
    'dee_james': ("Dee's letters and James's names",
                  "The app shows each group of ministers twice: as Dee's letters (one angel per letter) and as the "
                  "seven-letter names Geoffrey James forms by rotating them. Both are given because the sources "
                  'differ on how the names should be read.',
                  f'{PETERSON}, PDF pp156-157; {JAMES}, App. A p184 (PDF p194)'),
    'whole_day_six': ('Whole-day six (Sunday)',
                      "Six letters of Bobogel's ministers that serve through the whole of Sunday, used only on the "
                      '"Sabaoth day".', f'{PETERSON}, PDF pp156-157; Liber exercitii Heptarchici'),
    'ensign': ('Ensign of Creation',
               'A tablet proper to each King and Prince, made of tin and set at the seven angles of the Holy Seal '
               'in the Heptarchic working.', f'{PETERSON}, PDF p249, p259'),
    'holy_table': ('Holy Table',
                   'The table at which Dee and Kelley worked, with the Holy Seal (Sigillum Dei Aemeth) at its centre; '
                   'the Ensigns of Creation are set about the Seal.',
                   f'{PETERSON}, PDF p249, p259; esotericarchives.com, The Holy Table and Lamen'),
    'liber_scientiae': ('Liber Scientiae',
                        "Dee's Book of Knowledge: the 91 Parts of the Earth, their governing angels and the "
                        'twelve angelic Kings of the zodiac, each with a tribe of Israel and a quarter of the earth.',
                        f'{JAMES}, Book Four (PDF pp122-133)'),
    'zodiac_kings': ('Zodiac Kings',
                     'Twelve angelic Kings of Liber Scientiae, one for each sign. The app gives a body in a zodiacal '
                     "IAU constellation that sign's King; Ophiuchus and constellations off the zodiac get none (an "
                     'app rule). The Kings\' compass points follow James\'s table; Laycock gives different ones for '
                     'eight of them.', f'{JAMES}, App. A (PDF p196); {LAYCOCK}'),
    'parts_earth': ('Parts of the Earth',
                    'The 91 regions of the world known to Dee, each with a governing angel (its Governor), a number '
                    'of ministers and a zodiac King. The app finds the Part for your place by the nearest of its own '
                    'approximate region centres, so treat the match as a guide.',
                    f'{JAMES}, Book Four (PDF pp122-133); app gazetteer'),
    'aethyr': ('Aethyr (Aire)',
               'One of the thirty heavens or "airs" of Dee\'s later visions, from LIL (the first) to TEX (the '
               'thirtieth). Liber Scientiae places three of the Parts of the Earth in each (four in TEX).',
               f'{LAYCOCK}; {JAMES}, Book Four'),
    'tribe_face': ('Tribe and face',
                   'Each zodiac King of Liber Scientiae is paired with one of the twelve tribes of Israel and faces '
                   'a quarter of the earth (East, South-South-East and so on).', f'{JAMES}, Book Four table'),
    'enochian_letters': ('Enochian letters',
                         "The 21 letters of Dee's angelic alphabet (Un, Pa, Veh ...), from his table of 6 May 1583 "
                         '(Sloane MS 3188, f. 104). The "Enochian script" switch spells the screen in them; the words underneath stay English.',
                         f'British Library, Sloane MS 3188, f. 104; {LAYCOCK}'),
    'iau_zodiac': ('Sidereal zodiac of the IAU constellations',
                   'The app places each body in the real constellation behind it, using the official IAU boundaries '
                   '(Delporte 1930). The Sun crosses 13 of them along the ecliptic, of unequal size, Ophiuchus '
                   'included: there are no equal 30-degree signs and no ayanamsa.', 'IAU (Delporte 1930); app rule'),
    'ophiuchus': ('Ophiuchus',
                  'The Serpent-bearer, the thirteenth constellation the Sun passes through (late November to mid '
                  'December). Dee\'s twelve zodiac Kings have none for it, so a body there has no zodiac King.',
                  'IAU boundaries; app rule'),
    'off_zodiac': ('Off the zodiac',
                   'The Moon and planets can wander a little north or south of the ecliptic into constellations such '
                   'as Cetus, Orion or Sextans. The wheel names these and marks them in a different colour; they '
                   'have no zodiac King.', 'IAU boundaries; app rule'),
    'asc_mc': ('Ascendant and Midheaven',
               'The point of the ecliptic rising in the east at this moment (Ascendant, at 9 o\'clock on the wheel) '
               'and the point highest in the south (Midheaven, MC). Their constellations are shown like the planets\'.',
               'astronomy'),
    'topocentric': ('Seen from your place (topocentric)',
                    'The chart uses positions as seen from your spot on the Earth, not from its centre. This matters '
                    'most for the Moon, which can then lie in a different constellation near a boundary.',
                    'NASA JPL DE440s via Skyfield; checked against JPL Horizons'),
    'ingress': ('Entry (ingress)',
                'The moment a body crosses from one IAU constellation into the next. The calendar times these with '
                'NASA JPL data to within about half a minute of JPL Horizons for the Sun.', 'NASA JPL DE440s'),
    'markers': ('Moon phases and eclipses',
                "Astronomical moments shown for planning. The app's sources give no Heptarchic rule for them.",
                'NASA JPL DE440s'),
    'lmt': ('Local mean time (LMT)',
            'Clock time set by the Sun at your longitude, as before time zones. The app uses it when the Heptarchic '
            'day starts at midnight, and when there is no sunrise (polar day or night).', 'app rule'),
}

# ---------------------------------------------------------------- the names (glossary_names.csv)
NAMES_CSV = os.path.join(HERE, 'glossary_names.csv')
KIND_LABEL = {'heptarchic': 'Kings and Princes of the Heptarchy', 'zodiac': 'Zodiac Kings (Liber Scientiae)',
              'governor': 'Governors of the Parts of the Earth', 'aethyr': 'The thirty Aethyrs',
              'letter': 'Enochian letters'}


@st.cache_data(show_spinner=False)
def _names(mtime):
    try:
        d = pd.read_csv(NAMES_CSV, encoding='utf-8', dtype=str).fillna('')
    except Exception:
        return {}
    return {r['key']: (r['title'], r['text'], r['laycock_page'], r['kind']) for _, r in d.iterrows()}


def names():
    try:
        return _names(os.path.getmtime(NAMES_CSV))
    except OSError:
        return {}


def name_keys(name):
    """'Bobogel' -> ['n:Bobogel']; 'Baligon (= Carmara)' or 'Befafes (also Obelison)' -> both names; names that are
    not in the table are left out."""
    if not name:
        return []
    s = str(name).replace(')', '')
    parts = [s.split(' (')[0]] + [x.replace('=', '').replace('also', '').strip() for x in s.split(' (')[1:]]
    nm = names()
    return [k for k in ('n:' + x.strip() for x in parts if x.strip()) if k in nm]


def name_key(name):
    ks = name_keys(name)
    return ks[0] if ks else None


def known(key):
    return key in TERMS or key in names()


def title(key):
    return TERMS[key][0] if key in TERMS else names()[key][0]


def explain_md(key):
    if key in TERMS:
        t, text, src = TERMS[key]
        return f'**{t}**  \n{text}  \n\n<small>{src}</small>'
    t, text, page, _ = names()[key]
    cite = f'{LAYCOCK}, p. {page}' if page else ''
    return f'**{t}**  \n{text}' + (f'  \n\n<small>{cite}</small>' if cite else '')


# ---------------------------------------------------------------- the buttons
_POP_KEY = 'key' in inspect.signature(st.popover).parameters
_SEEN = '_gloss_page_seen'


def new_page():
    """Start a fresh register of the terms explained on this page (called by app.py at the start of every run)."""
    try:
        st.session_state[_SEEN] = set()
    except Exception:
        pass


def _seen():
    try:
        return st.session_state.get(_SEEN)
    except Exception:
        return None


def chips(keys, where, names_too=()):
    """A row of small buttons; each opens a short explanation. keys: TERMS keys; names_too: angelic names as shown
    (they are looked up in glossary_names.csv). where: a unique prefix for this row. A term already explained
    elsewhere on the page is left out."""
    ks = [k for k in keys if k in TERMS] + [k for n in names_too for k in name_keys(n)]
    seen = _seen()
    ks = [k for k in dict.fromkeys(ks) if seen is None or k not in seen]
    if seen is not None:
        seen.update(ks)
    if not ks:
        return
    try:
        row = st.container(horizontal=True, gap='small')
    except TypeError:                     # an older Streamlit: one under another
        row = st.container()
    with row:
        for k in ks:
            kw = dict(key=f'gl_{where}_{k}') if _POP_KEY else {}
            with st.popover(title(k), icon=':material/info:', **kw):
                st.markdown(explain_md(k), unsafe_allow_html=True)


def full_list():
    """Every term and name, for the About page."""
    st.markdown('**Terms**')
    for k, (t, text, src) in sorted(TERMS.items(), key=lambda kv: kv[1][0].lower()):
        st.markdown(f'**{t}**: {text} <small>({src})</small>', unsafe_allow_html=True)
    nm = names()
    for kind, label in KIND_LABEL.items():
        rows = sorted((v for v in nm.values() if v[3] == kind), key=lambda v: v[0].split()[-1].lower())
        if not rows:
            continue
        with st.expander(f'{label} ({len(rows)})'):
            for t, text, page, _ in rows:
                st.markdown(f'**{t}**: {text}' + (f' <small>(Laycock p. {page})</small>' if page else ''),
                            unsafe_allow_html=True)
    st.caption("Names checked against D. C. Laycock, The Complete Enochian Dictionary (revised edition 1994; Weiser "
               "2001), cited by page. The explanations are the app's own words.")


# ================================================================ who's who: names you can tap (user request, Dec 2026:
# "make the names of Kings, Princes, Ministers and Angels pop-up windows, with a short summary of who they are and
# what they do"). Each name is a small button; tapping it opens a window. Kings and Princes add how Dee saw them
# (De Heptarchia Mystica, ch. 4, "Some notice of peculiar forms and attire, wherein the Kings, Princes and Ministers
# appeared", ff. 40r-44r, in Peterson's edition at esotericarchives.com), paraphrased in the app's own words.
HM = "Dee, *De Heptarchia Mystica*"
HM4 = f'{HM}, ch. 4 (ff. 40r-44r)'

# name: (how Dee saw him, what he says or is said to do, source)
WHO = {
    'Bobogel': ("He appeared in a black velvet coat laced with gold, a velvet cap with a black feather, a long beard "
                "and a gilt rapier, and said he wore these robes for the sake of his government, not of himself.",
                "Carmara calls him King and Prince of Nobility: work for anything that belongs to the estate of a "
                "good ruler is done through him and his ministers.", f'{HM4}; {HM}, ch. 3 (f. 37r)'),
    'Bornogo': ("He appeared in a red robe with a gold circlet and showed his seal, saying that what is desired of "
                "him shall be fulfilled.", None, f'{HM4}; {HM}, ch. 2'),
    'Babalel': ("He appeared crowned with gold in a long whitish robe, the left sleeve very white and the right "
                "black, seeming to stand on water, with his name written on his forehead.",
                "He calls himself the King mighty and wonderful in the waters, whose power is in the depths of the "
                "waters.", f'{HM4}; {HM}, ch. 3 (f. 37r)'),
    'Befafes': ("He appeared in a long red robe with a gold circlet and a golden girdle bearing his name; opening "
                "his breast he looked lean and seemed to have feathers under his robes.",
                "Babalel calls him Prince of the seven princes who are Princes of the Waters. Also called Obelison.",
                HM4),
    'Bynepor': ("He appeared as a king, with his Prince next after him and then his 42 ministers.", None, HM4),
    'Butmono': ("He appeared in a red robe with a golden circlet and showed his seal.",
                "In Dee's record he points to his seal and says that the spirits living within the earth are subject "
                "to it: with it one may govern, unlock and lay open the earth's inner parts. Dee noted that this "
                "office belongs under King Bnaspol, whose Prince is Blisdon, and could not explain why Butmono spoke "
                "of it.", f'{HM4}; {HM}, ch. 3 (f. 37r)'),
    'Bnaspol': ("He appeared in a red robe with a crown; his Prince followed him, and after him his ministers.",
                None, HM4),
    'Blisdon': ("He appeared in a robe of many colours with a gold circlet and showed his seal.",
                "Dee expected Blisdon to prove the proper Prince of King Bnaspol, whose office is the earth.",
                f'{HM4}; {HM}, ch. 3 (f. 37r)'),
    'Bnapsen': ("He appeared as a king with a crown on his head.", None, HM4),
    'Brorges': ("He appeared in red; when he opened his clothes, flames of fire too terrible for mortal eyes burst "
                "from his sides, and his name was tossed to and fro in the flames.", None, HM4),
    'Baligon': ("The same mighty King first described as Carmara (among the angels, Marmara). He appeared in a long "
                "purple gown with a triple crown of gold and a golden measuring rod divided into three equal parts.",
                "As Carmara he calls the other Kings and Princes and directs the whole Heptarchic teaching.", HM4),
    'Carmara': ("He appeared in a long purple gown with a triple crown of gold and a golden measuring rod divided "
                "into three equal parts (described under his other name, Baligon).",
                "He calls the other Kings and Princes and directs the whole Heptarchic teaching.", HM4),
    'Bagenol': ("He had not yet appeared under the name Bagenol; Dee identifies him with Prince Hagonel.", None, HM4),
    'Hagonel': ("At Carmara's call Hagonel appeared with 42 ministers standing on a globe, and seemed to embrace "
                "the company.", "The Sons of Light and their Sons are subject to his command and are his servants.",
                HM4),
    'Blumaza': ("He had not yet appeared under that name in Dee's record.", None, HM4),
    'Bralges': ("He appeared in a red robe with a circlet, the last of the seven who held up the seven-pointed star "
                "(the Heptagonon stellare).",
                "The powers under him are invisible: they appeared like little white smokes without form, and all "
                "the world seemed bright.", HM4),
}

# weekday: (how the King's 42 ministers appeared, {row (= part of the day): what that row did}, note)
COMPANY = {
    'Sunday': ("Seven were dressed soberly and gravely like their King; the rest were dressed almost like "
               "ruffians or revellers, and the last seven seemed women in front and men behind; they danced, leapt "
               "and kissed. When the first of the sage ones lifted his foot, his letter, L, appeared beneath it.",
               {1: 'grew together into one flame of fire and sank into the fiery globe',
                2: 'fell down like drops of metal', 3: 'clasped together and fell in a thick smoke',
                4: 'joined together and vanished like drops of water', 5: 'fell down like a storm of hail',
                6: 'simply vanished'}, ''),
    'Tuesday': ("Each had a letter on his forehead; they stood seven in a row and six deep, and at the end all 42 "
                "dived into the water and vanished.",
                {1: 'wore gold circlets; their letters lay between their feet with water running over them, and they '
                    'threw water up and it became clouds',
                 2: 'threw water up and it became hail and snow'}, ''),
    'Thursday': ("They appeared formless, like ghosts or smoke, each with a little glittering spark of fire in the "
                 "middle holding his letter.",
                 {1: 'were red as blood', 2: 'were less red, with larger sparks', 3: 'were like whitish smoke',
                  4: 'were of various colours', 5: 'were of various colours', 6: 'were of various colours'}, ''),
    'Wednesday': ("They stood round a little round hill of clay with their letters in the palms of their hands. Far "
                  "behind them stood a great crowd of ugly figures, spirits of perdition that keep the earth and its "
                  "treasure for the King.", {}, ''),
    'Saturday': ("They held a round table and tossed it in fiery flames; the letters of their names were in the "
                 "table.", {}, ''),
    'Friday': ("They appeared as bright people, and the whole air swarmed with creatures; they took the letters "
               "from their foreheads and set them in a circle. Dee notes that the King himself governs them.",
               {}, ''),
    'Monday': ("Under Prince Bralges the powers are invisible, like little white smokes without form.",
               {1: 'held the fair crowns of gold, nearest the Prince', 3: 'went off lamenting',
                5: 'sank into the globe, each in a fire of his own', 6: 'fell with smoke into the globe'},
               "Dee's chapter 4 sets these letters (O E S N G L E ...) under the 42 ministers of Prince Hagonel, "
               "called by King Carmara; James's table gives them to Blumaza. The row descriptions are from that "
               "vision."),
}
SIX_SEVEN = ("Dee's tables set each King's 42 in six rows of seven letters, one row for each part of the day. Each "
             "letter stands for one angel; Carmara also says the ministers are six, whose names have seven letters "
             "each. Dee noted that he could not reconcile reckoning by six and by seven.")


def _bare(name):
    return str(name).split(' (')[0].strip()


def person_md(name):
    """The window for a King, Prince, Governor, Aethyr or zodiac King: who he is (glossary_names.csv), and for the
    Heptarchic angels also how Dee saw him and what he does."""
    nm = names()
    parts, cites = [], []
    for k in name_keys(name) or ['n:' + _bare(name)]:
        bare = k[2:]
        row = nm.get(k)
        if row:
            t, text, page, _ = row
            parts.append(f'**{t}**  \n{text}')
            if page:
                cites.append(f'{LAYCOCK}, p. {page}')
        w = WHO.get(bare)
        if w:
            look, does, src = w
            if not row:
                parts.append(f'**{bare}**')
            parts.append(f'*In Dee\'s vision:* {look}' + (f'  \n*What he does:* {does}' if does else ''))
            cites.append(src)
    if not parts:
        parts.append(f'**{_bare(name)}**')
    return '  \n\n'.join(parts) + (f"  \n\n<small>{'; '.join(dict.fromkeys(cites))}</small>" if cites else '')


def _seen_add(keys):
    seen = _seen()
    if seen is not None:
        seen.update(keys)


def _safe(s):
    return ''.join(c if c.isalnum() else '_' for c in str(s))


def name_pop(label, name, where, big=False):
    """One tappable name: a button labelled e.g. 'King Bobogel' that opens a window about him."""
    _seen_add(name_keys(name))
    kw = dict(key=f"{'gpbig' if big else 'gp'}_{where}_{_safe(_bare(name))}") if _POP_KEY else {}
    with st.popover(label, **kw):
        st.markdown(person_md(name), unsafe_allow_html=True)


def names_row(items, where, big=False):
    """items: [(label, name), ...] shown side by side, wrapping onto the next line on a narrow screen."""
    items = [(l, n) for l, n in items if n and str(n).strip() not in ('', '-', '— (none)')]
    if not items:
        return
    try:
        row = st.container(horizontal=True, gap='small')
    except TypeError:
        row = st.container()
    with row:
        for label, n in dict.fromkeys(items):
            name_pop(label, n, where, big)


def _ministers(weekday, part):
    import enochian_layer as el
    return el.ministers_for(weekday, part), el.BY_DAY.loc[weekday]


def _letters_md(weekday, part, letters, g):
    look, rows, note = COMPANY.get(weekday, ('', {}, ''))
    return (f"**{letters}**  \nDee's letters for part {part} of {weekday}'s day, under King {_bare(g['king'])} and "
            f"Prince {_bare(g['prince'])}. {SIX_SEVEN}" + (f"  \n\n*How the 42 appeared:* {look}" if look else '')
            + (f'  \n\n{note}' if note else '')
            + f"  \n\n<small>{HM4}; {HM}, ch. 3 (f. 37r); {PETERSON}, PDF p157; {JAMES}, App. A p184 (PDF p194)</small>")


def _minister_md(weekday, part, k, name, letters, g, times):
    look, rows, note = COMPANY.get(weekday, ('', {}, ''))
    row = rows.get(part)
    return (f"**{name}**  \nA minister of part {part} of {weekday}'s Heptarchic day{times}, serving King "
            f"{_bare(g['king'])} and Prince {_bare(g['prince'])}. The ministers carry out their King's office: "
            f"{g['realm_plain']}."
            + (f"  \n\nIn Dee's vision the ministers of this row {row}." if row else '')
            + (f'  \n\n{note}' if note and row else '')
            + f"  \n\nJames reads the row's seven letters ({letters}) as seven names by turning them round; this is "
              f"name {k} of 7. Dee records nothing about any one minister on his own."
            + f"  \n\n<small>{HM4}; {JAMES}, App. A p184 (PDF p194)</small>")


def minister_row(weekday, part, where, times='', now=False, label=None):
    """One part of the day as a full-width row: its letters and James's seven names, each a button with a window."""
    m, g = _ministers(weekday, part)
    p = m['part']
    box = st.container(border=True, key=f"{'mnow' if now else 'mrow'}_{where}_{part}")
    with box:
        st.markdown(label or (f"**Part {part}**" + (f" · {times}" if times else '') + (' · now' if now else '')))
        if not p or not p['names_dee_letters']:
            st.caption('-')
            return
        letters = p['names_dee_letters']
        tt = f' ({times})' if times else ''
        try:
            row = st.container(horizontal=True, gap='small')
        except TypeError:
            row = st.container()
        with row:
            kw = dict(key=f'gpl_{where}_{part}') if _POP_KEY else {}
            with st.popover(letters, **kw):
                st.markdown(_letters_md(weekday, part, letters, g), unsafe_allow_html=True)
            for k, name in enumerate((p['names_james_rotation'] or '').split(), 1):
                kw = dict(key=f'gpm_{where}_{part}_{k}') if _POP_KEY else {}
                with st.popover(name, **kw):
                    st.markdown(_minister_md(weekday, part, k, name, letters, g, tt), unsafe_allow_html=True)


def whole_day_row(weekday, where):
    m, g = _ministers(weekday, 1)
    w = m['whole_day']
    if not w or not w['names_dee_letters']:
        return
    with st.container(border=True, key=f'mrow_{where}_whole'):
        st.markdown('**Whole day** (Sunday only)')
        kw = dict(key=f'gpl_{where}_whole') if _POP_KEY else {}
        with st.popover(w['names_dee_letters'], **kw):
            st.markdown(f"**{w['names_dee_letters']}**  \nSix of Bobogel's ministers who, with their King and the "
                        "seal of their Prince, take 'the whole body of the day'. They are used only on the Sabbath "
                        f"(Sunday). James gives no such group.  \n\n<small>{PETERSON}, PDF pp156-157; Liber exercitii "
                        "Heptarchici</small>", unsafe_allow_html=True)


def css():
    """Looks of the name buttons and the rows of ministers."""
    try:
        import theme
        P = theme.PALETTE
        a, g, mu = P['aurora'], P['glow'], P['aurora_muted']
    except Exception:
        a, g, mu = '#bde188', '#e7fd9b', '#879574'
    return f"""<style>
    [class*="st-key-gpbig_"] button p {{ font-family: Georgia, serif; font-size: 1.3rem; color: {a}; }}
    [class*="st-key-gpl_"] button p {{ font-family: ui-monospace, Consolas, monospace; color: {g}; letter-spacing: .04em; }}
    [class*="st-key-mrow_"], [class*="st-key-mnow_"] {{ border-radius: 10px !important; padding: .45rem .6rem !important; }}
    [class*="st-key-mnow_"] {{ border: 2px solid {a} !important; background: rgba(189,225,136,0.12); }}
    [class*="st-key-mrow_"] button p, [class*="st-key-mnow_"] button p {{ font-size: .88rem; }}
    [class*="st-key-rccard_"] {{ background: rgba(38,37,44,0.62); border: 1px solid {mu}80 !important;
        border-radius: 12px !important; padding: .8rem 1rem !important; }}
    [class*="st-key-rccard_"] h4 {{ margin: 0 0 .25rem; color: {g}; font-family: Georgia, serif; font-size: 1.08rem; }}
    </style>"""
