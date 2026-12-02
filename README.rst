==========================
Plover Vipe
==========================

Vipe (Norwegian stenography system) support for Plover.

It remaps W to V and Z to N.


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
ord (tid: tidene/tidende), vinner det vanligste. ``*EPBD`` gir alltid -ende.

Nye endelser: ``*T`` = {^t}, ``TK*E`` = {^de}, ``*EPBD`` = {^ende}, ``*TS`` = {^ste}, ``A*PB`` = {^a}.


The steno keyboard chart. 
--------------------------

This chart contains the letters for norwegian steno
https://docs.google.com/drawings/d/1m3cIkRPlEk2SmmVI_mmRBNIiuxUh-wDy2_A_Pn_ZUZQ/edit?usp=sharing


this chart contains most of the letter combinations
https://docs.google.com/drawings/d/1TlvdrWSf1BHJG6P3KkEr4j49XLYwzMm85dw4BtpkfPo/edit?usp=sharing



Recommended Usage
-----------------

Since the Vipe dictionary will change in the future, it it highly recommended to create a separate dictionary with your own mappings.


Installation
------------
Right click on the Plover shortcut and choose "open file path". Right click on the shortcut for plover again and choose "open file path" once again. Now you should be in the Plover folder under open steno project. It should contain the uninstall program, among others. Make sure none of the files or programs are marked. Hold down Shift and right click (not on any of the programs or the folder) in the dropdown menu you should be able to open powershell. In powershell, paste the plover_console.exe -s... command below and hit enter. 


Windows

.. code:: powershell

	.\plover_console.exe -s plover_plugins install git+https://github.com/nikolasnjerve/Plover__Vipe

Mac

.. code:: bash

	/Applications/Plover.app/Contents/MacOS/Plover -s plover_plugins install https://github.com/nikolasnjerve/Plover__Vipe


Special Thanks
--------------

Special thanks to Martin Koerner for letting me use Regenpfeifer as a template for Vipe.

License
-------

This plugin is licensed under GPLv3, or any later version.

