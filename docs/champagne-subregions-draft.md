# Champagne sub-regions — draft table (2026-12-23)

**Status: draft, not wired into any stage.** Nothing here changes a record, the
build or the map. It is the table a curator would review before it becomes a
checked-in JSON like `scripts/_lib/fr/parcel_area_communes.json`.

## Sources (public, regulator-issued)

| id | document | where | note |
|---|---|---|---|
| A | Cahier des charges AOC « Champagne », décret du 22 novembre 2010 (`decret_22nov2010_champagne.pdf`, PDO-FR-A1359) | EU register attachment `productSpecifications[0]`, uri 8209 (`scripts/_lib/eambrosia_register.py`) | sha256 `6730b889…054aaa`. Register vintage, so possibly older than BO Agri's; re-read against BO Agri before wiring. |
| B | INAO product page « Champagne » | https://www.inao.gouv.fr/node/9132 (modified 28 Jan 2016) | Lists « quatorze régions » by name only. |

Not used: map.parcelles.app (its terms forbid extraction and reuse; see the
session of 2026-12-23).

## Table 1 — the geography the cahier states (source A, section X 1° a)

Quotes are verbatim from the extracted text.

| Group (cahier's term) | Members named | Departments | Verbatim |
|---|---|---|---|
| La Côte d'Île-de-France | Montagne de Reims; vallée de la Marne; Côte des Blancs; Côte du Sézannais | Marne (the vallée de la Marne continues into southern Aisne and Seine-et-Marne) | « la Côte d'Ile-de-France dans la Marne, ainsi que les versants des vallées associées, regroupant du nord au sud la Montagne de Reims, la vallée de la Marne (qui se prolonge dans le sud de l'Aisne et jusqu'en Seine-et-Marne), la Côte des Blancs et la Côte du Sézannais pour les secteurs les plus emblématiques » |
| La Côte de Champagne | Vitryat marnais; Montgueux | Marne; Aube | « la Côte de Champagne avec le Vitryat marnais et le secteur aubois de Montgueux » |
| La Côte des Bar | Bar-sur-Aubois (east); Bar séquanais (west) | Aube; Haute-Marne | « la Côte des Bar entrecoupée de multiples vallées, réunissant le Bar-sur-Aubois à l'est et le Bar séquanais à l'ouest, dans l'Aube et la Haute-Marne » |

The cahier assigns **no commune** to any of these. A commune-level split needs
another public source.

## Table 2 — INAO's fourteen regions (source B)

Names only; no commune lists on the page.

| # | Region | Cahier group it falls under (A), where A says so |
|---|---|---|
| 1 | Massif de Saint-Thierry | not named in A |
| 2 | Butte de Nogent l'Abbesse | not named in A |
| 3 | Vallée de la Vesle | not named in A |
| 4 | Vallée de l'Ardre | not named in A |
| 5 | Montagne de Reims | Côte d'Île-de-France |
| 6 | Région d'Épernay | not named in A |
| 7 | Vallée de la Marne et vallées affluentes | Côte d'Île-de-France (« vallée de la Marne ») |
| 8 | Vallée du Surmelin | not named in A |
| 9 | Côte des Blancs | Côte d'Île-de-France |
| 10 | Région de Congy – Villevenard | not named in A |
| 11 | Côte de Sézanne | Côte d'Île-de-France (« Côte du Sézannais ») |
| 12 | Région de Vitry-le-François | Côte de Champagne (« Vitryat marnais ») |
| 13 | Butte de Montgueux | Côte de Champagne (« secteur aubois de Montgueux ») |
| 14 | Côte des Bar | Côte des Bar |

"Côte du Sézannais" (A) and "Côte de Sézanne" (B) are read as the same area; a
curator should confirm. Rows marked "not named in A" are placed only by B.

## Table 3 — cru communes (source A, section II, b and c)

17 communes may add « grand cru » and « premier cru » (Marne): Ambonnay, Avize,
Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne,
Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay,
Verzy. Another 44 may add « premier cru » only (list in A, II c).

This confirms two open rows in CURATOR_TODO: the grand-cru override carries 16
codes and omits Oger (now inside Blancs-Coteaux, INSEE 51612).

## Other statements in A worth a card line

- Section IV: the Vitryat (arrondissement de Vitry-le-François) and the Aube
  communes Arsonval, Cunfin, Dolancourt and Jaucourt keep a parcel area approved
  by INAO's national committee (7–8 Nov 1990; 23 Jun 1994, 8 Sep 1994, 19 May 1995).

## Open questions for the curator

1. Which table is the product: Table 1 (three cahier groups, quotable) or
   Table 2 (fourteen regions, richer, but communes unassigned)?
2. A commune-level source for either table. Candidates not yet read: the zone
   lists INAO links from its product page (« Zone de production des raisins »),
   the cahier's own section IV annexes, the plans inventory already in the build.
3. Check the BO Agri cahier is not newer than the register's of 22 Nov 2010.

## If approved, the wiring would follow the existing pattern

A checked-in `scripts/_lib/fr/champagne_subregions.json` (group → members,
verbatim quote, source, verified date), a test that each quote appears in the
extracted cahier, a panel field and a card line citing source A, and
`appellation_notes.json` untouched. Not started.
