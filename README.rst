==========================
Plover Vipe
==========================

Vipe (Norwegian stenography system) support for Plover.

It remaps W to V and Z to N.


Hovedordboken
-------------

``vipe_hoved-ordbok.json`` er én samlet hovedordbok, i likhet med Plovers engelske ``main.json``: Vipes egne
slag og ordboken fra Norsk ordbank (laget med norsk-plover-ordbokgenerator), til sammen omtrent
295 000 slag. Er det samme slaget brukt i begge, vinner Vipe. Du trenger ikke lenger
``norsk_ordbank.json`` i Plover.

Ord som ville slukt et vanlig ordpar, har fått nye slag. Plover velger alltid det lengste
oppslaget, så ``TKU/HRES`` = dulles gjorde at «du leste» ble «dulles te». Nå er dulles ``TKULS``.
Omtrent 11 000 sjeldne ord er flyttet slik (se ``frasekonflikter.py`` i norsk-plover-ordbokgenerator).


Bøyninger (stavingsregler)
--------------------------

Vipe har norske stavingsregler og en ordliste (``norske_ord.txt``, alle normerte bøyningsformer i
Norsk ordbank, rangert etter Språkbankens N-gram). Plover limer da endelser riktig på ordet foran:

- sykkel + {^er} = sykler, sykkel + {^ene} = syklene
- problem + {^et} = problemet, rom + {^et} = rommet
- gå + {^er} = går, ny + {^t} = nytt, vakker + {^ere} = vakrere, kjenne + {^te} = kjente

Endelsen kan skrives som eget slag (``SOEUBLG/TPHE`` = syklene) eller med en endelsestast i samme
slag (``SOEURBLG`` = sykler; -R = er, -G = ing, -S = es, -N = en). Reglene ga riktig form for 97 %
av bøyningsformene i Norsk ordbank. Uregelmessige ord (ha → hadde, stor → større) står i ordboken.

``TPHE`` ({^ene}) velger selv mellom -ene og -ende: bil → bilene, les/lese → lesende. Er begge ekte
ord (tid: tidene/tidende), vinner det vanligste. ``TPH*E`` gir alltid -ende.

Endelser som også er ord (``{:endelse:de:det}``, se ``plover_vipe/meta.py``):

- ``T`` = {^t} eller «ta», ``TKE`` = {^de} eller «det», ``STE`` = {^ste} eller «sted», ``A`` = {^a} eller «alle»
- Endelsen limes på bare når det blir et ord i ordlisten: stor + T = stort, leve + TKE = levde, jente + A = jenta.
  Ellers skrives ordet: er + TKE = er det.
- Etter vanlige funksjonsord og hjelpeverb (``uten_endelse.txt``) skrives alltid ordet: har + TKE = har det.


Special Thanks
--------------

Special thanks to Martin Koerner for letting me use Regenpfeifer as a template for Vipe.

License
-------

This plugin is licensed under GPLv3, or any later version.

