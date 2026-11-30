# 2.2. Com xerren les IDE entre elles

Per parlar entre elles, les IDE fan fent servir un llenguatge comú que anomenem
serveis web. Un servei web ve a ser com un idioma pensat per a que les màquines
puguin xerrar entre elles.

Hi ha diferents tipus de serveis web i cadascun s'empra per una cosa diferent.
Els que utilitzem més son els següents:

- **WMS (web map service).** Serveix per demanar imatges de mapes per a poder
  visualitzar-les sobre la cartografia. També permet consultar els atributs d'un
  element concret.
- **WFS (web feature service).** Aquest serveix per demanar els objectes
  vectorials per a poder, per exemple, fer seleccions espacials (com a la
  [4.4](../modul-4-visor-generic/04-seleccio-espacial-alfanumerica.md)).
- **WCS (web coverage service).** Té diferents utilitats però l'empram molt per
  consultar, per exemple, l'altitud d'un punt.
- **CSW (catalog web service).** Serveix per a consutlar els catàlegs de
  metadades.

<figure markdown>
  ![Infografia Serveis web OGC, estàndards per a la compartició de dades geogràfiques: WMS, servei de mapes a la web; WMTS, servei de tessel·les de mapes; WFS, servei d'objectes a la web; WCS, servei de cobertures a la web; CSW, servei de catàleg a la web; WPS, servei de processament a la web](img/02-serveis-ogc.jpg){ .captura }
  <figcaption>Els principals serveis web de l'OGC i per a què serveix cadascun.</figcaption>
</figure>

Quan estàs fent servir el visor de l'IDE menorca constantment el vostre
ordinador està fent peticions a múltiples serveis web. Només obrir-lo, de fet,
ja es fan 60 o 70 peticions a diferents serveis. Va una mica així:

<figure markdown>
  ![Còmic de cinc vinyetes amb dos ordinadors, el del visor i un servidor amb casquet de dormir. 1: el visor demana la llista de capes (GetCapabilities). 2: demana la imatge de la capa 26 en unes coordenades i un zoom (GetMap). 3: demana els atributs de l'objecte on s'ha fet clic (GetFeatureInfo, o GetFeature d'un WFS si també es vol la geometria). 4: demana la llegenda (GetLegendGraphic). 5: i així amb totes les interaccions del visor; ara toca fer l'exercici](img/02-vinyetes-serveis-web.jpg){ .captura }
  <figcaption>Cada cosa que fas al visor és una petició a un servei web.</figcaption>
</figure>

??? info "Abans de fer l'exercici, llegeix aquest panell: què és un XML?"
    Un XML (*eXtensible Markup Language*) és un format de fitxer de text pla
    dissenyat per emmagatzemar i intercanviar dades estructurades de manera que
    siguin fàcils de llegir tant per a les persones com per als programes
    informàtics (és, per exemple, l'idioma base amb què responen els serveis web
    clàssics com WMS, WFS o CSW).

    La informació s'hi organitza de manera jeràrquica en forma d'arbre, seguint
    aquestes regles bàsiques:

    - Etiquetes personalitzades: Les dades s'envolten amb etiquetes d'obertura i
      tancament que descriuen què són (per exemple, `<layer>Parcela</layer>`).
    - Nius d'elements: Les etiquetes es poden posar unes dins de les altres per
      crear nivells de detall (pares i fills), sempre tancant-les en l'ordre
      invers al que s'han obert. Per exemple layer té fills com name o title.
    - Atributs: Les etiquetes d'obertura poden incloure informació addicional en
      forma de `nom="valor"` (per exemple, `<layer queryable=0>` per assenyalar
      que aquella capa no es pot consultar GetFeatureInfo sobre aquella capa).

## Exercici: interpretant l'idioma dels ordinadors. Els serveis web

- [ ] 1. Obre el visor IDE Menorca.
- [ ] 2. Carrega la capa de cadastre. Un cop carregada fes clic sobre la 'i' que
  hi ha al costat de la icona d'encendre o apagar la capa al menú de capes
  carregades.
- [ ] 3. Això que s'ha obert és un xml. Es la resposta que ha fet el servidor
  del cadastre a la nostra petició 'GetCapabilities' del seu servei. Analitza
  aquest fitxer XML i mira de respondre les preguntes següents a la
  **plantilla d'exercicis**.

    - **Cada quan s'actualitzen les dades de cadastre?**
    - **Quantes capes hi ha en aquest servei?**
    - **En quants sistemes de referència suporta peticions aquest servei?**
    - **On podriem trucr per demanar alguna cosa o informar d'un error d'aquest
      servei?**
    - **Quina són les úniques capes consultable del servei?**
