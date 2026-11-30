# Captures difuminades

Algunes captures del visor restringit ensenyen dades que no són públiques:
números d'expedient, referències cadastrals, números de registre. Com que
aquest repositori i el lloc web són públics, aquestes dades surten
difuminades.

## On són les originals

Les captures sense difuminar **no són al repositori**. Són a
`_origen/captures-sense-difuminar/`, una carpeta que el `.gitignore` deixa
fora. Tenen el mateix nom que la captura difuminada.

Si has baixat el projecte de GitHub, aquesta carpeta no hi és. Hi ha una
còpia a la unitat S:, a `_Marc V\Cistella\captures-sense-difuminar-supersecretasdelamuerte`.
Copia-la a `_origen/captures-sense-difuminar/`.

## Captures difuminades

| Captura | Què s'hi ha difuminat | Com |
|---|---|---|
| `docs/formacio/mig/modul-5-visor-restringit/img/05-expedients-mapa.png` | Els punts i els números dels expedients del mapa | Fusió amb una captura neta de la mateixa vista (`05-expedients-mapa-neta.png`) |
| `docs/formacio/mig/modul-5-visor-restringit/img/05-llista-expedients.png` | La referència cadastral, els números d'expedient de la llista i les etiquetes del mapa | Requadres i detecció d'etiquetes |
| `docs/formacio/mig/modul-5-visor-restringit/img/05-fitxa-expedient.png` | El número d'expedient (títol i camp), l'exercici, el tipus i la descripció del tipus, el número i la data del registre d'entrada, la data d'inici, la referència cadastral i les etiquetes del mapa | Requadres i detecció d'etiquetes |

Les ordres exactes són a l'apartat [Ordres](#ordres).

## Posar-hi les originals

Per veure les captures sense difuminar en una còpia local, copia les
originals damunt les difuminades:

```bash
cp _origen/captures-sense-difuminar/05-expedients-mapa.png  docs/formacio/mig/modul-5-visor-restringit/img/
cp _origen/captures-sense-difuminar/05-llista-expedients.png docs/formacio/mig/modul-5-visor-restringit/img/
cp _origen/captures-sense-difuminar/05-fitxa-expedient.png   docs/formacio/mig/modul-5-visor-restringit/img/
```

> **Compte. No en facis commit ni les pugis.** El lloc és públic: si les
> originals arriben a GitHub, les dades queden publicades, i esborrar-les
> després no les treu de l'historial. Per tornar a les difuminades:
> `git checkout -- docs/formacio/mig/modul-5-visor-restringit/img/`.

## Difuminar una captura nova

```bash
python tools/difumina.py ruta/captura.png --caixa x0,y0,x1,y1
```

L'script desa primer l'original a `_origen/captures-sense-difuminar/` i
després la difumina al seu lloc. `python tools/difumina.py --help` explica
les tres maneres de marcar què es difumina. Afegeix la captura a la taula
d'aquest document.

Les captures del visor es retallen abans de difuminar: es treu el marc del
navegador, que en una captura de 1282×818 és `crop((1, 87, 1281, 817))`.

## Ordres

Les que s'han fet servir, sobre les originals ja retallades:

```bash
D=docs/formacio/mig/modul-5-visor-restringit/img
O=_origen/captures-sense-difuminar
V="--exclou 0,100,848,106 --exclou 0,100,10,695 --exclou 838,100,848,695 --exclou 14,165,40,270"

python tools/difumina.py $D/05-expedients-mapa.png --neta $O/05-expedients-mapa-neta.png \
  --zona 0,100,1025,688 --copia-neta 0,688,1025,730

python tools/difumina.py $D/05-llista-expedients.png --etiquetes 0,100,848,695 $V \
  --exclou 62,135,670,636 --caixa 349,159,443,176 --caixa 317,247,431,349 --caixa 505,683,562,698

python tools/difumina.py $D/05-fitxa-expedient.png --etiquetes 0,100,848,695 $V \
  --exclou 62,135,670,636 --exclou 142,200,746,555 --caixa 349,159,443,176 \
  --caixa 197,205,275,219 --caixa 385,266,445,282 --caixa 385,283,435,299 \
  --caixa 385,300,420,318 \
  --caixa 385,317,465,333 --caixa 385,334,490,352 --caixa 385,351,515,367 \
  --caixa 385,369,465,385 --caixa 471,637,547,655 --caixa 583,632,657,652 \
  --caixa 505,683,562,698
```
