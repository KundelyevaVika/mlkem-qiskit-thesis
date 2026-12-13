## Správa o priebehu mojej práce:

31.08 – 06.09:

- oboznámila som sa so zadaním, vytvorila som si dokument na poznámky a začala som si doň zapisovať.

- preštudovala som témy, ku ktorým som si robila poznámky: kryptografia, postkvantová kryptografia, základy KEM, typy ML-KEM, úlohy generovania kľúčov, zapuzdrenia a rozbalenia, pochopila som, prečo algoritmus Shora predstavuje hrozbu pre RSA a kryptografiu založenú na eliptických krivkách.

07.09 – 13.09:

- preštudovala som témy, ku ktorým som si robila poznámky: výpočty modulo q, centrovaná modulárna reprezentácia, vektory a matice modulo q, sčítanie a násobenie polynómov, faktorový okruh, negacyklické pretekanie a základná rovnica LWE. 

- pochopila som, prečo malý chybový vektor e sťažuje obnovu tajného kľúča.

- v rámci študijnej úlohy som v Pythone implementovala sčítanie polynómov a negacyklické násobenie polynómov.

14.09 – 20.09:

- preštudovala som témy, ku ktorým som si robila poznámky: LWE, Ring-LWE, Module-LWE a ML-KEM.

- v rámci študijnej úlohy som v Pythone vytvorila štruktúru pre polynóm, vektor polynómov a maticu polynómov a implementovala násobenie matice a vektora nad zjednodušeným polynomiálnym okruhom.

- prešla som si matematické základy tém KEM, ML-KEM, modulárnej aritmetiky, LWE a polynomiálnych faktorových okruhov.

21.09 – 27.09:

- prešla som si matematické základy tém: zjednodušený okruh R7 = Z7[x]/(x^2 + 1), negacyklická konvolúcia, maticová reprezentácia, Ring-LWE a Module-LWE.

- rozobrala som matematiku zjednodušeného príkladu Ring-LWE, zložitosť Groverovho algoritmu a ternárne koeficienty.

28.09 – 04.10:

- na práci som nepracovala.

05.10 – 11.10:

- prešla som si matematické základy tém: komplexne združené čísla, matice a vektory v kvantovom počítaní, qubity, superpozícia, Diracov zápis, Blochova sféra, kvantové hradlá, globálna a relatívna fáza, tenzorový súčin, kvantový obvod, meranie jedného qubitu, previaznutie, superhusté kódovanie, reverzibilné klasické operácie a štandardné kvantové funkcie (orákulum).

12.10 - 18.10:

- prešla som si matematické základy tém: Veta o nemožnosti klonovania, Deutschov algoritmus, konštantná funkcia, vyvážená funkcia, Deutschov-Jozsov algoritmus, Bernsteinov-Vaziraniho algoritmus, kvantová Fourierova transformácia, algoritmus kvantového odhadu fázy, základy Shorovho algoritmu.

19.10 - 25.10:

- pridala som poznámky, ktoré som si robila počas celého obdobia, keď som sa učila teóriu.

- spustila som skutočnú implementáciu ML-KEM v Pythone pomocou modulu "oqs".

- implementovala som prvú ukážkovú úlohu Ring-LWE v Pythone.

- implementovala som hrubú silu na ukážkovej úlohe Ring-LWE v Pythone.

- prešla som si teóriu Groverovho algoritmu.

- implementovala som jednoduchý Groverov algoritmus v Pythone.

26.10 - 01.11:

- pomocou Groverovho algoritmu som označila jeden stav zo 4 stavov, jeden stav z 8 stavov a dva stavy v malom vyhľadávacom priestore v kvantových obvodoch v Pythone.

02.11 - 08.11:

- na práci som nepracovala.

09.11 - 15.11:

- na práci som nepracovala.

16.11 - 22.11:

- podrobnejšie som si prešla všetky materiály podľa svojich poznámok
- vytvorila som schému fungovania kryptografie s ML-KEM
- vytvorila som funkcie na kódovanie a dekódovanie tajomstva pomocou bitových reťazcov a na vytvorenie všetkých možných kombinácií koeficientov pre kandidátov
- overila som funkčnosť funkcií metódou úplného prehľadávania (otestovaním všetkých možností)
- na papieri som vypočítala príklad, ktorý budem riešiť pomocou Groverovho algoritmu
- vytvorila som predikátovú funkciu pre kandidáta a funkciu na nájdenie všetkých platných kandidátov
- implementovala som prvý kvantový útok pomocou Groverovho algoritmu. V tejto úlohe som orákulu vopred dala bitové reťazce s odpoveďami, takže odpovede poznal.
- spustila som iteráciu „orákulum + difúzia“ 0-krát
- spustila som iteráciu „orákulum + difúzia“ 1-krát
- spustila som iteráciu „orákulum + difúzia“ optimálny počet krát
- spustila som iteráciu „orákulum + difúzia“ príliš veľa krát
- vykonala som merania
- porovnala som výsledky
- vypočítala som pravdepodobnosť nameranie platného tajomstva
- zobrazila som obvody a výsledky meraní vo forme obrázkov

23.11 - 29.11:

- na práci som nepracovala.

30.11 - 06.12:

- na práci som nepracovala.

07.12 - 13.12:

- vytvorila som Constraint-Based Oracle, ktorý sám nájde a označí správne stavy.
- vykonala som škálovacie experimenty s počtom koeficientov v rozsahu 1 – 4 v ideálnej simulácii.
- vykonala som experiment s vlastnou simuláciou šumu a so šumovým modelom založeným na reálnom zariadení IBM.
- pripravila som kód na spustenie na reálnom kvantovom počítači IBM.
- spustila som program na skutočnom kvantovom počítači IBM.
- porovnala som výsledky zo simulácií s výsledkami zo skutočného spustenia.