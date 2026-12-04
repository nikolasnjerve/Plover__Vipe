"""Endelser som bare limes på når resultatet er et ekte ord.

Bruk i ordboken:  {:endelse:de:det}

Plover limer endelsen («de») på ordet foran med stavingsreglene (leve + de = levde). Hvis det
ikke blir et ord i ordlisten (norske_ord.txt), skrives reserveordet («det») som et vanlig ord i
stedet: «er» + {:endelse:de:det} = «er det». Uten reserveord limes endelsen på som vanlig.

Etter vanlige funksjonsord og hjelpeverb (uten_endelse.txt) brukes alltid reserveordet, fordi
«har» + de = «harde» og «kan» + t = «kant» er ekte ord, men nesten aldri det du mener.
"""

import os

from plover import system
from plover.meta.attach import meta_attach
from plover.orthography import add_suffix


_UTEN_ENDELSE = None


def _uten_endelse():
    global _UTEN_ENDELSE
    if _UTEN_ENDELSE is None:
        sti = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dictionaries", "uten_endelse.txt")
        try:
            with open(sti, encoding="utf-8") as f:
                _UTEN_ENDELSE = {l.strip().lower() for l in f if l.strip() and not l.startswith("#")}
        except OSError:
            _UTEN_ENDELSE = set()
    return _UTEN_ENDELSE


def _er_ord(ord_):
    ord_liste = system.ORTHOGRAPHY_WORDS
    return ord_ in ord_liste or ord_.lower() in ord_liste


def endelse(ctx, arg):
    endelse_, _, reserve = arg.partition(":")
    siste = ctx.last_action.word or ""
    if (siste and ctx.last_action.orthography and not ctx.last_action.next_attach
            and siste.lower() not in _uten_endelse()):
        if _er_ord(add_suffix(siste, endelse_)):
            return meta_attach(ctx, "^" + endelse_)
    if reserve:
        action = ctx.new_action()
        action.text = reserve
        return action
    return meta_attach(ctx, "^" + endelse_)
