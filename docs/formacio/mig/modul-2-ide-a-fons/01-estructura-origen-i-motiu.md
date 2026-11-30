# 2.1. Estructura, origen i motiu de les IDE

En el curs bàsic ja vam veure el concepte d'Infraestructura de Dades
Espacials, vam descobrir quins elements la componen i vam aprendre que tot
plegat pren sentit sobretot quan hi ha múltiples administracions o organismes
que comparteixen dades
([mòdul 3 del curs bàsic](../../basic/modul-3-ide/index.md)). També vam aprendre
que hi ha una normativa que regula i defineix com ha de ser una IDE i quins són
els elements que ha de contenir
([3.2 del curs bàsic](../../basic/modul-3-ide/02-marc-legal.md)).

Ens aturarem ara, per un moment, en la normativa. D'acord que no és el tema més
sexy de l'univers però necessitem explicar dos conceptes que se'n deriven i són
importants. Serà curtet.

Tot això de les IDE a Europa neix amb la directiva Europea INSPIRE que es va
promoure des de l'àmbit ambiental. L'objectiu era aconseguir disposar
d'informació geogràfica de manera àgil i veraç per afrontar els reptes
ambientals, independentment dels límits administratius i de l'organisme que la
produís. La idea era homologar els canals de les dades geogràfiques perquè
cada administració faci circular les dades que genera en l'exercici de les
seves competències.

??? info "Vols saber-ne més sobre la directiva INSPIRE?"
    La Directiva INSPIRE (Directiva 2007/2/CE) és una norma de la Unió Europea
    creada per resoldre un problema molt concret: la natura i el medi ambient no
    entenen de fronteres, però els mapes de les administracions sí. Quan hi ha
    un incendi forestal, una riuada o es vol estudiar el canvi climàtic, cal
    ajuntar mapes de diferents països i regions administratives. Abans
    d'INSPIRE, cada administració feia els mapes a la seva manera —amb formats
    incompatibles, idiomes diferents i sistemes de coordenades propis—, com
    peces de puzle de caixes diferents que no encaixaven mai.

    Per posar-hi ordre, INSPIRE es basa en **quatre principis que seran
    obligatoris per a totes les administracions d'Europa** (a Espanya
    s'apliquen mitjançant la Llei 14/2010, o LISIGE):

    - **No duplicar feines:** Si una administració ja ha creat una dada (per
      exemple, el mapa de carreteres o els límits d'un parc natural), cap altra
      administració l'ha de tornar a dibuixar de zero; s'ha de poder aprofitar
      i reutilitzar directament.
    - **Cal fer fitxes descriptives de cada dada (metadades):** Cada mapa ha
      d'anar acompanyat d'una fitxa descriptiva —com la fitxa d'un llibre a una
      biblioteca— que expliqui qui l'ha fet, quan es va actualitzar, amb quina
      precisió i sota quines condicions es pot usar, per saber si la informació
      és fiable (les veuràs a la
      [4.3](../modul-4-visor-generic/03-metadades.md)).
    - **Tot s'ha de compartir per internet fixant uns mateixos estàndards
      tècnics (interoperabilitat):** Les administracions han de publicar els
      mapes en línia (a través dels geoportals i les Infraestructures de Dades
      Espacials) parlant el mateix "idioma tècnic" —mateixos formats, serveis
      web i sistemes de referència— perquè, quan els ajuntis en un visor o un
      programa, encaixin automàticament sense haver de fer conversions manuals.
    - **Hi ha uns determinats conjunts de dades mínims que s'han de
      publicar:** La directiva marca una llista obligatòria de 34 temes clau
      sobre el territori i el medi ambient (com el relleu, l'aigua, les
      parcel·les cadastrals, els transports o els espais protegits) que tots
      els països europeus han de tenir preparats i accessibles per garantir que
      la informació bàsica hi sigui sempre.

    <figure markdown>
      ![Infografia Directiva INSPIRE: conjunts de dades dels annexos. Annex I: sistemes de referència, quadrícules geogràfiques, noms geogràfics, unitats administratives i adreces. Annex II: parcel·les cadastrals, xarxes de transport, hidrografia, llocs protegits i elevacions. Annex III: cobertes terrestres, imatges de satèl·lit, geologia, edificis i sòls](img/01-inspire-annexos.jpg){ .captura }
      <figcaption>Alguns dels temes dels tres annexos d'INSPIRE.</figcaption>
    </figure>

A partir de la directiva INSPIRE s'han anat creant normatives i reglaments a
nivell Europeu, així com legislació nacional. A Espanya la transposició de la
directiva INSPIRE és la **Llei 14/2010, de 5 de juliol (LISIGE):** *Llei
sobre les infraestructures i els serveis d'informació geogràfica a Espanya*. És
la norma estatal que transposa la Directiva INSPIRE, crea el marc de la
**IDEE** (*Infraestructura de Datos Espaciales de España*), regula el Consell
Superior Geogràfic i obliga totes les administracions públiques espanyoles
(estatal, autonòmica com l'IDEIB i insular/local com l'IDE Menorca) a publicar
les seves dades sota aquests estàndards.

??? info "Vols saber-ne més: INSPIRE, guies tècniques i reglaments"
    El portal oficial d'INSPIRE
    (<https://knowledge-base.inspire.ec.europa.eu/index_en>) de la Comissió
    Europea (*INSPIRE Knowledge Base*) estructura tota la seva documentació
    tècnica i normativa en **dos grans nivells jeràrquics**: les **Regles
    d'Implementació (*Implementing Rules*, IR)** i les **Guies Tècniques
    (*Technical Guidelines*, TG)**.

    **Quina diferència hi ha entre ambdós conceptes?**

    - **Regles d'Implementació (*Implementing Rules* — IR):** Són **actes
      jurídics vinculants** (Reglaments o Decisions de la Comissió Europea)
      publicats al *Diari Oficial de la Unió Europea (DOUE)*. Tenen rang de llei
      i són d'**obligat compliment** per a tots els Estats membres (i, per tant,
      per a les administracions espanyoles com l'IDEIB o l'IDE Menorca).
      Defineixen *què* s'ha d'aconseguir (requisits, terminis, estructura
      general), però sense lligar-se a una tecnologia concreta que pugui quedar
      obsoleta.
    - **Guies Tècniques (*Technical Guidelines* — TG):** Són **documents
      tècnics de referència no vinculants** jurídicament, però indispensables a
      la pràctica. Expliquen *com* implementar tecnològicament les Regles
      d'Implementació fent servir estàndards internacionals oberts (com les
      normes **ISO** o els estàndards de l'**OGC** com WMS, WFS, CSW o GML). Si
      una administració segueix les Guies Tècniques, té garantit el compliment
      automàtic de les Regles d'Implementació.

    <figure markdown>
      ![Esquema: la Directiva INSPIRE es desplega en Regles d'Implementació (reglaments UE obligatoris, què s'ha de fer) i Guies Tècniques (estàndards de referència, com fer-ho), que cobreixen cinc components: metadades, dades, serveis, compartició i seguiment; a sota, la Llei estatal LISIGE (Llei 14/2010), transposició de la directiva a Espanya](img/01-inspire-ir-tg.jpg){ .captura }
      <figcaption>De la directiva europea a la llei espanyola.</figcaption>
    </figure>

    **Classificació de guies i reglaments segons l'estructura d'INSPIRE**

    La pàgina d'INSPIRE agrupa aquests dos nivells dins dels **cinc components
    tècnics** de la directiva:

    | Component INSPIRE | Regles d'Implementació (IR) — Obligatòries (Llei) | Guies Tècniques (TG) — Recomanades (Com fer-ho) |
    |---|---|---|
    | **1. Metadades** | **Reglament (CE) 1205/2008** (i correcció d'errors). Defineix els elements mínims per descriure conjunts de dades i serveis. | *Technical Guidance for the implementation of INSPIRE dataset and service metadata based on ISO/TS 19139* (Explica com codificar el XML de metadades seguint estàndards ISO 19115 / 19119 / 19139). |
    | **2. Especificacions de dades** *(Interoperabilitat)* | **Reglament (UE) 1089/2010** (modificat pels Reglaments **102/2011**, **1253/2013** i **1312/2014**). Fixa els sistemes de referència, catàlegs d'objectes i regles d'harmonització dels 34 temes. | **34 Guies Tècniques d'Especificacions de Dades** (una per a cadascun dels temes dels Annexos I, II i III: *Parcel·les cadastrals*, *Hidrografia*, *Usos del sòl*, etc.) amb els esquemes d'aplicació GML/UML. |
    | **3. Serveis de xarxa** *(Network Services)* | **Reglament (CE) 976/2009** (modificat pel **Reglament (UE) 1088/2010**). Estableix la qualitat de servei, rendiment i operacions de localització, visualització, descàrrega i transformació. | Guies Tècniques per a cada tipus de servei basades en estàndards OGC/ISO:<br>– *Discovery Services* (basada en **OGC CSW**).<br>– *View Services* (basada en **OGC WMS / WMTS**).<br>– *Download Services* (basada en **OGC WFS / WCS / Atom**).<br>– *Transformation Services* (basada en **OGC WPS**). |
    | **4. Compartició de dades i serveis** *(Data & Service Sharing)* | **Reglament (UE) 268/2010**. Regula les condicions d'accés i ús de les dades espacials per part de les institucions i organismes de la UE. | *Guidance on the Regulation on access to spatial data sets and services* (Recomanacions sobre llicències obertes, condicions d'ús i transparència). |
    | **5. Seguiment i informes** *(Monitoring & Reporting)* | **Decisió d'Execució (UE) 2019/1372** (substitueix la Decisió 2009/442/CE). Obliga a calcular i reportar anualment els indicadors d'estat de la IDE. | *Technical Guidance for the implementation of INSPIRE Monitoring and Reporting* (Defineix les fórmules dels 19 indicadors i el format dels informes anuals). |

Com a resultat del desenvolupament d'aquesta normativa durant els darrers quasi
20 anys, a Espanya, cada administració ha desenvolupat la seva pròpia IDE de
manera que sigui capaç d'interoperar amb les altres, i així a cada nivell, cada
administració aporta la informació que es deriva de l'exercici de les seves
competències. A Menorca vam publicar el primer portal de cartografia l'any 2008.

!!! info "Per què és una bona idea"
    La idea és bona perquè permet evitar repetir treballs que ja han fet altres,
    disposar sempre de les dades actualitzades i poder donar valor afegit a les
    teves dades gràcies a les dades dels altres.

## Exercici: descobrint les diferents IDE d'Espanya

- [ ] 1. Obre la pàgina web de la IDEE (<https://www.idee.es/>) localitza el
  visualitzador, accedeix i obre el cadastre.
- [ ] 2. Obre la pàgina de l'IDEIB (<https://www.caib.es/sites/ideib/ca/inici/>)
  i fes el mateix. Compara les imatges.
- [ ] 3. Per últim obre la pàgina de IDE Menorca (<https://ide.cime.es>) i fes
  el mateix. Busca el cadastre i carrega'l.
- [ ] 4. Escriu a la **plantilla d'exercicis** quines conclusions n'extreus
  d'aquest exercici.
