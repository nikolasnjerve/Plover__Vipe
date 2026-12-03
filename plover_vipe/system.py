
KEYS = (
    '#',
    'S-', 'T-', 'K-', 'P-', 'V-', 'H-', 'R-',
    'A-', 'O-',
    '*',
    '-E', '-U',
    '-F', '-R', '-P', '-B', '-L', '-G', '-T', '-S', '-D', '-N',
)

IMPLICIT_HYPHEN_KEYS = ('A-', 'O-', '-E', '-U', '*')

SUFFIX_KEYS = ('-R', '-G', '-S', '-D', '-N')

NUMBER_KEY = '#'

NUMBERS = {
    'S-': '1-',
    'T-': '2-',
    'P-': '3-',
    'H-': '4-',
    'A-': '5-',
    'O-': '0-',
    '-F': '-6',
    '-P': '-7',
    '-L': '-8',
    '-T': '-9',
}

UNDO_STROKE_STENO = '*'

# Stavingsregler for endelser skrevet som {^er}, {^ene}, {^te} osv. Reglene lager forslag,
# og ordlisten (ORTHOGRAPHY_WORDLIST) velger det forslaget som er et ekte ord:
# sykkel + er = sykler, problem + et = problemet, rom + et = rommet, gå + er = går.
# Uregelmessige ord (ha -> hadde, stor -> større) står i ordboken i stedet.
ORTHOGRAPHY_RULES = [
    # jente + er = jenter, lese + er = leser: e-en faller bort foran en endelse som begynner med vokal
    (r"^(.+)e \^ ([aeiouyæøå].*)$", r"\1\2"),
    # sykkel + er = sykler, gammel + e = gamle: dobbel konsonant + e[lnr] mister e og én konsonant
    (r"^(.*[aeiouyæøå])([bdfgklmnprstv])\2e([lnr]) \^ ([aeiouyæøå].*)$", r"\1\2\3\4"),
    # vinter + er = vintrer, åpen + e = åpne, vakker + ere = vakrere: e[lnr] mister e
    (r"^(.+[^aeiouyæøå])e([lnr]) \^ ([aeiouyæøå].*)$", r"\1\2\3"),
    # rom + et = rommet, dum + e = dumme: kort vokal + én konsonant dobles
    (r"^(.*[^aeiouyæøå][aeiouyæøå])([bdfgklmnprstv]) \^ ([aeiouyæøå].*)$", r"\1\2\2\3"),
    # viktig + t = viktig
    (r"^(.+ig) \^ t$", r"\1"),
    # grønn + t = grønt
    (r"^(.*)([bdfgklmnprstv])\2 \^ t$", r"\1\2t"),
    # leve + de = levde, lese + te = leste
    (r"^(.+)e \^ (de|te|t)$", r"\1\2"),
    # kjenne + te = kjente, spille + te = spilte
    (r"^(.*)([bdfgklmnprstv])\2e? \^ (te|t|de)$", r"\1\2\3"),
    # lærer + ene = lærerne, spiller + ene = spillerne
    (r"^(.+)er \^ ene$", r"\1erne"),
    # gå + er = går, tro + er = tror
    (r"^(.+[aiouyæøå]) \^ er$", r"\1r"),
    # ny + t = nytt, blå + t = blått
    (r"^(.+[aeiouyæøå]) \^ t$", r"\1tt"),
    # nasjonal + et = nasjonalt
    (r"^(.+)nal \^ et$", r"\1nalt"),
    # les + ende = lesende (trengs for aliaset ene -> ende under)
    (r"^(.+) \^ (ende)$", r"\1\2"),
]

# {^ene} (TPHE) prøver også -ende, og ordlisten velger: bil + ene = bilene, les + ene = lesende.
# Er begge ekte ord (tid: tidene/tidende), vinner det vanligste. *EPBD gir alltid -ende.
ORTHOGRAPHY_RULES_ALIASES = {"ene": "ende"}

# Alle normerte bøyningsformer i Norsk ordbank, rangert etter bruk (Språkbankens N-gram).
ORTHOGRAPHY_WORDLIST = "norske_ord.txt"

KEYMAPS = {
    'Gemini PR': {
        '#'         : ('#1', '#2', '#3', '#4', '#5', '#6', '#7', '#8', '#9', '#A', '#B', '#C'),
        'S-'        : ('S1-', 'S2-'),
        'T-'        : 'T-',
        'K-'        : 'K-',
        'P-'        : 'P-',
        'V-'        : 'W-',
        'H-'        : 'H-',
        'R-'        : 'R-',
        'A-'        : 'A-',
        'O-'        : 'O-',
        '*'         : ('*1', '*2', '*3', '*4'),
        '-E'        : '-E',
        '-U'        : '-U',
        '-F'        : '-F',
        '-R'        : '-R',
        '-P'        : '-P',
        '-B'        : '-B',
        '-L'        : '-L',
        '-G'        : '-G',
        '-T'        : '-T',
        '-S'        : '-S',
        '-D'        : '-D',
        '-N'        : '-Z',
        'no-op'     : ('Fn', 'pwr', 'res1', 'res2'),
    },
    'Keyboard': {
        '#'         : ('1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '='),
        'S-'        : ('a', 'q'),
        'T-'        : 'w',
        'K-'        : 's',
        'P-'        : 'e',
        'V-'        : 'd',
        'H-'        : 'r',
        'R-'        : 'f',
        'A-'        : 'c',
        'O-'        : 'v',
        '*'         : ('t', 'g', 'y', 'h'),
        '-E'        : 'n',
        '-U'        : 'm',
        '-F'        : 'u',
        '-R'        : 'j',
        '-P'        : 'i',
        '-B'        : 'k',
        '-L'        : 'o',
        '-G'        : 'l',
        '-T'        : 'p',
        '-S'        : ';',
        '-D'        : '[',
        '-N'        : '\'',
        'arpeggiate': 'space',
        # Suppress adjacent keys to prevent miss-strokes.
        'no-op'     : ('z', 'x', 'b', ',', '.', '/', ']', '\\'),
    },
    'Passport': {
        '#'    : '#',
        'S-'   : ('S', 'C'),
        'T-'   : 'T',
        'K-'   : 'K',
        'P-'   : 'P',
        'V-'   : 'W',
        'H-'   : 'H',
        'R-'   : 'R',
        'A-'   : 'A',
        'O-'   : 'O',
        '*'    : ('~', '*'),
        '-E'   : 'E',
        '-U'   : 'U',
        '-F'   : 'F',
        '-R'   : 'Q',
        '-P'   : 'N',
        '-B'   : 'B',
        '-L'   : 'L',
        '-G'   : 'G',
        '-T'   : 'Y',
        '-S'   : 'X',
        '-D'   : 'D',
        '-N'   : 'Z',
        'no-op': ('!', '^', '+'),
    },
    'Stentura': {
        '#'    : '#',
        'S-'   : 'S-',
        'T-'   : 'T-',
        'K-'   : 'K-',
        'P-'   : 'P-',
        'V-'   : 'W-',
        'H-'   : 'H-',
        'R-'   : 'R-',
        'A-'   : 'A-',
        'O-'   : 'O-',
        '*'    : '*',
        '-E'   : '-E',
        '-U'   : '-U',
        '-F'   : '-F',
        '-R'   : '-R',
        '-P'   : '-P',
        '-B'   : '-B',
        '-L'   : '-L',
        '-G'   : '-G',
        '-T'   : '-T',
        '-S'   : '-S',
        '-D'   : '-D',
        '-N'   : '-Z',
        'no-op': '^',
    },
    'TX Bolt': {
        '#'    : '#',
        'S-'   : 'S-',
        'T-'   : 'T-',
        'K-'   : 'K-',
        'P-'   : 'P-',
        'V-'   : 'W-',
        'H-'   : 'H-',
        'R-'   : 'R-',
        'A-'   : 'A-',
        'O-'   : 'O-',
        '*'    : '*',
        '-E'   : '-E',
        '-U'   : '-U',
        '-F'   : '-F',
        '-R'   : '-R',
        '-P'   : '-P',
        '-B'   : '-B',
        '-L'   : '-L',
        '-G'   : '-G',
        '-T'   : '-T',
        '-S'   : '-S',
        '-D'   : '-D',
        '-N'   : '-Z',
    },
    'Treal': {
        '#'    : ('#1', '#2', '#3', '#4', '#5', '#6', '#7', '#8', '#9', '#A', '#B'),
        'S-'   : ('S1-', 'S2-'),
        'T-'   : 'T-',
        'K-'   : 'K-',
        'P-'   : 'P-',
        'V-'   : 'W-',
        'H-'   : 'H-',
        'R-'   : 'R-',
        'A-'   : 'A-',
        'O-'   : 'O-',
        '*'    : ('*1', '*2'),
        '-E'   : '-E',
        '-U'   : '-U',
        '-F'   : '-F',
        '-R'   : '-R',
        '-P'   : '-P',
        '-B'   : '-B',
        '-L'   : '-L',
        '-G'   : '-G',
        '-T'   : '-T',
        '-S'   : '-S',
        '-D'   : '-D',
        '-N'   : '-Z',
        'no-op': ('X1-', 'X2-', 'X3'),
    },
}

DICTIONARIES_ROOT: str = 'asset:plover_vipe:dictionaries'
DEFAULT_DICTIONARIES = ('vipe_hoved-ordbok.json', 'vipe_commands.json')
