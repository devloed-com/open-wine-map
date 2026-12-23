"""Champagne grand cru / premier cru village overrides (id_denomination_geo 56, 57)
against the cahier's own lists (décret du 22 novembre 2010, section II b and c:
17 communes for « grand cru », 44 for « premier cru » of which the 17 are part).

A commune nouvelle keeps the code of its seat, so a commune the cahier names by
a former name is drawn through its own code: Oger went into Blancs-Coteaux (51612)
on 2018-01-01 and is 51411. The first override drew the 16 other communes and
dropped Oger (found 2026-12-23 against the cahier and VITACEAE's CC-BY table of
the 2025 cahier, data.gouv.fr)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from _lib.dgc_village_overrides import DGC_SEAT_ONLY, DGC_VILLAGE_INSEE  # noqa: E402
from _lib.fr.former_communes import FormerCommunes  # noqa: E402
from _lib.geom_chain import override_seats, union_from_insee  # noqa: E402
from shapely.geometry import box, mapping, shape  # noqa: E402

GRAND_CRU = {
    "51007": "Ambonnay",
    "51029": "Avize",
    "51030": "Aÿ (Aÿ-Champagne)",
    "51044": "Beaumont-sur-Vesle",
    "51079": "Bouzy",
    "51153": "Chouilly",
    "51196": "Cramant",
    "51331": "Louvois (commune déléguée of Val de Livre)",
    "51338": "Mailly-Champagne",
    "51367": "Le Mesnil-sur-Oger",
    "51411": "Oger (commune déléguée of Blancs-Coteaux)",
    "51413": "Oiry",
    "51450": "Puisieulx",
    "51536": "Sillery",
    "51576": "Tours-sur-Marne",
    "51613": "Verzenay",
    "51614": "Verzy",
}


def test_grand_cru_is_the_cahiers_seventeen():
    assert DGC_VILLAGE_INSEE["56"] == frozenset(GRAND_CRU)
    assert len(GRAND_CRU) == 17


def test_oger_is_drawn_by_its_own_code_not_blancs_coteaux():
    assert "51411" in DGC_VILLAGE_INSEE["56"]
    assert "51612" not in DGC_VILLAGE_INSEE["56"]


def test_premier_cru_holds_every_grand_cru():
    assert DGC_VILLAGE_INSEE["56"] <= DGC_VILLAGE_INSEE["57"]


# --- merged communes: draw only the villages the cahier names ----------------
# Aÿ-Champagne (51030) = Aÿ + Bisseuil + Mareuil-sur-Aÿ; Val de Livre (51564) =
# Louvois + Tauxières-Mutry; Blancs-Coteaux (51612) = Vertus + Voipreux + Gionges
# + Oger. A commune nouvelle keeps its seat's code, so a code in the table can
# stand for the whole merger or for one village.

def _layer():
    """Blancs-Coteaux and Aÿ-Champagne as unit squares laid side by side."""
    vertus, voipreux, gionges, oger = (box(0, 0, 4, 1), box(4, 0, 5, 1), box(5, 0, 7, 1), box(7, 0, 9, 1))
    ay, bisseuil, mareuil = box(0, 5, 3, 6), box(3, 5, 6, 6), box(6, 5, 9, 6)
    whole = {
        "51612": vertus.union(voipreux).union(gionges).union(oger),
        "51030": ay.union(bisseuil).union(mareuil),
    }
    former = FormerCommunes(
        geoms={"51651": mapping(voipreux), "51271": mapping(gionges), "51411": mapping(oger),
               "51064": mapping(bisseuil), "51347": mapping(mareuil)},
        names={"51651": "Voipreux", "51271": "Gionges", "51411": "Oger",
               "51064": "Bisseuil", "51347": "Mareuil-sur-Ay"},
        seats={"51612": mapping(vertus), "51030": mapping(ay)},
        seat_names={"51612": "Vertus", "51030": "Ay"},
        predecessors={"51612": {"51612", "51651", "51271", "51411"},
                      "51030": {"51030", "51064", "51347"}},
        successor={"51651": "51612", "51271": "51612", "51411": "51612",
                   "51064": "51030", "51347": "51030"},
    )
    return whole, former


def test_the_seat_only_table_covers_both_crus():
    assert DGC_SEAT_ONLY["56"] == frozenset({"51030"})
    assert DGC_SEAT_ONLY["57"] == frozenset({"51612"})
    assert DGC_SEAT_ONLY["56"] <= DGC_VILLAGE_INSEE["56"]
    assert DGC_SEAT_ONLY["57"] <= DGC_VILLAGE_INSEE["57"]


def test_grand_cru_draws_the_seat_of_ay_champagne_not_the_merger():
    whole, former = _layer()
    codes = {"51030", "51411"}
    seats = override_seats("56", former, {"51030": "Aÿ-Champagne"})
    geom, stats = union_from_insee(codes, whole, former, seats)
    assert shape(mapping(box(0, 5, 3, 6))).within(geom)
    assert not geom.intersects(box(3.1, 5.1, 8.9, 5.9)), "Bisseuil and Mareuil are premier cru only"
    assert geom.intersects(box(7.1, 0.1, 8.9, 0.9)), "Oger is drawn by its own outline"
    assert stats["seats_narrowed"]


def test_premier_cru_draws_vertus_voipreux_oger_but_not_gionges():
    whole, former = _layer()
    codes = {"51612", "51651", "51411"}
    seats = override_seats("57", former, {"51612": "Blancs-Coteaux"})
    geom, _ = union_from_insee(codes, whole, former, seats)
    for part in (box(0, 0, 4, 1), box(4, 0, 5, 1), box(7, 0, 9, 1)):
        assert part.buffer(-0.01).within(geom)
    assert not geom.intersects(box(5.1, 0.1, 6.9, 0.9)), "Gionges is not in the cahier's list"


def test_premier_cru_keeps_ay_champagne_whole():
    whole, former = _layer()
    seats = override_seats("57", former, {})
    assert "51030" not in seats
    geom, _ = union_from_insee({"51030"}, whole, former, seats)
    assert geom.equals(whole["51030"])


def test_without_the_seat_layer_nothing_is_narrowed():
    whole, _ = _layer()
    assert override_seats("56", FormerCommunes(), {}) == {}
    geom, _ = union_from_insee({"51030"}, whole, FormerCommunes(), {})
    assert geom.equals(whole["51030"])


def test_bisseuil_mareuil_and_tauxieres_are_premier_cru():
    """The cahier's premier cru list names Bisseuil, Mareuil-sur-Ay and Tauxières
    (II c). They are former communes of Aÿ-Champagne (51030) and Val de Livre
    (51564), which stay whole in the premier cru set — only grand cru is narrowed
    to the seat of Aÿ and to Louvois."""
    premier = DGC_VILLAGE_INSEE["57"]
    assert {"51030", "51564"} <= premier
    assert "51030" not in DGC_SEAT_ONLY["57"]
    assert "51564" not in DGC_SEAT_ONLY.get("57", ())
    assert "51564" not in DGC_VILLAGE_INSEE["56"], "Tauxières is premier cru only"
