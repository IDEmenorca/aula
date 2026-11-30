# 5.5. Accés als expedients des del visor restringit

## Objectiu

En acabar aquesta secció sabràs d'on surten els expedients del visor
restringit i com en pots consultar les dades.

## D'on surten

Els expedients del visor surten de **SilmeExpedientes**, el gestor
d'expedients que fan servir els ajuntaments. Al mapa hi surten
els que tenen la **referència cadastral** informada: cada expedient és un punt
damunt la seva parcel·la.

El visor restringit es connecta amb SilmeExpedientes per obtenir les dades de
l'expedient. Així les pots consultar des del mateix visor.

<figure markdown>
  ![Visor restringit amb l'ortofoto d'Es Migjorn Gran i, a l'arbre de capes, la capa (2019-2020) Llicències Urbanístiques del grup Urbanisme Es Migjorn Gran, dins Segons període, encesa; al mapa, els punts dels expedients, de diversos colors, i els seus números, difuminats](img/05-expedients-mapa.png){ .captura }
  <figcaption>Les llicències urbanístiques del 2019-2020 d'Es Migjorn Gran. Els números dels expedients surten difuminats.</figcaption>
</figure>

!!! info "Per què cal omplir bé l'expedient"
    Si l'expedient té la **data** i el **sentit de finalització**, el punt
    sap que l'expedient s'ha acabat. Així els administradors poden configurar
    el visor perquè mostri només els expedients finalitzats o només els
    actius, i el resultat és fiable. Si hi falten aquestes dades, no ho és.

## Consultar un expedient

1. **Encén la capa** d'expedients que vulguis, amb la **i** marcada. Ho has
   vist a la [secció 5.2 del curs](02-capes-i-mapes-de-fons.md).

2. **Fes clic damunt un punt.** Si en aquell lloc hi ha més d'un expedient,
   surt la llista. Tria'n un.

    <figure markdown>
      ![Finestra Informació amb el resum de les afectacions d'una referència cadastral, difuminada, i el missatge Hi ha múltiples expedients en aquesta ubicació. Selecciona'n un, amb una llista de sis números d'expedient, també difuminats](img/05-llista-expedients.png){ .captura }
      <figcaption>Diversos expedients en un mateix punt.</figcaption>
    </figure>

3. **Mira'n les dades.** S'obre la fitxa de l'expedient. Si al punt només
   n'hi ha un, la fitxa s'obre directament, sense llista.

    <figure markdown>
      ![Finestra de l'expedient amb les pestanyes Dades Generals, Dades de l'Obra, Subjectes actius, Documents, Exp. Relacionats i Cadastre; a Dades Generals, el tipus, l'exercici, el número d'expedient, la descripció del tipus, el número i la data del registre d'entrada, la data d'inici, la data de fi, la data de resolució i el sentit de resolució; les dades de l'expedient surten difuminades](img/05-fitxa-expedient.png){ .captura }
      <figcaption>La fitxa de l'expedient, amb les dades repartides en pestanyes.</figcaption>
    </figure>

!!! info "Les consultes queden registrades"
    Cada vegada que consultes un expedient, queda registrat en una
    auditoria: qui hi ha accedit i quan.
