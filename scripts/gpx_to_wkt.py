#!/usr/bin/env python3
"""Convert the official VMVS GPX tracks into simplified WKT geometries.

Writes instance-data/vmvs/vmvs-tracks.ttl. The GPX files are not kept in the
repository: download them from the official site (URLs below) into a folder
and pass it as argument:

    python3 scripts/gpx_to_wkt.py <folder-with-gpx>

Method: track points read from <trkpt> in file order; Douglas-Peucker
simplification (shapely, preserve_topology=False) with a tolerance of
0.0001 degrees (about 8-11 m in the VMVS area); coordinates rounded to 5
decimal places (about 1 m); WGS84 longitude/latitude (GeoSPARQL default
CRS84). The walking pathway is a MULTILINESTRING with one line per stage,
in stage order. Requires: pip install shapely
"""
import pathlib
import re
import sys

from shapely.geometry import LineString

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instance-data" / "vmvs" / "vmvs-tracks.ttl"
TOLERANCE = 0.0001
DECIMALS = 5
BASE = "https://www.viamatildica.it/wp-content/uploads/gpx/"
RIGHTS = ("Derived from the GPX tracks of the Associazione Via Matildica del Volto Santo "
          "(www.viamatildica.it), used under CC BY as confirmed by the profile author on 2026-12-01; "
          "the source site states no licence.")

# Main walking pathway, stages 1-11, as linked from https://www.viamatildica.it/tappa/<nn>/
WALKING = [
    "Via-Matildica-2026.01-Tappa-01-Mantova-San-Benedetto.gpx",
    "02SanbenedettoGuastalla-4.gpx",
    "Via-Matildica-2026-Tappa-03-Guastalla-Reggio.gpx",
    "Via-Matildica-2026-Tappa-04-Reggio-Emilia-Canossa.gpx",
    "Tappa-05-Canossa-Carpineti-2026-03.gpx",
    "Via-Matildica-2026-Tappa-06-Carpineti-Toano.gpx",
    "Via-Matildica-2026-Tappa-07-Toano-Gazzano2026-03.gpx",
    "Tappa-08-Gazzano-San-Pellegrino-2026-03-1.gpx",
    "Via-Matildica-2026-Tappa-09-San-Pellegrino-Barga.gpx",
    "Via-Matildica-2026-Tappa-10-Barga-Borgo-a-Mozzano.gpx",
    "2025-07-28-Tappa-11-Borgo-Mozzano-Lucca.gpx",
]
# Cycle-touring route, as linked from https://www.viamatildica.it/bicicletta/
CYCLING = ["Via-Matildica-2026-Cicloturismo.gpx"]
# Walking variants (main track of each variant page /tappa/04b/, 05b, 07b, 08b)
VARIANTS = {
    "vmvsVariant4B5B": ("Variants 4B Reggio Emilia - Montalto and 5B Montalto - Carpineti",
                        ["Via-Matildica-2026-Tappa-04B-Reggio-Emilia-Montalto.gpx",
                         "Via-Matildica-2026-Tappa-05B-Montalto-Carpineti.gpx"]),
    "vmvsVariant7B": ("Variant 7B Toano - Gazzano (variante Modena)",
                      ["Via-Matildica-2026-da-Toano-a-Gazzano-variante-modena-su-frana.gpx"]),
    "vmvsVariant8B": ("Variant 8B Gazzano - San Pellegrino (variante invernale)",
                      ["Via-Matildica-2026-Gazzano-San-Pellegrino-senza-Pietravolta.gpx"]),
}
# Stops (aop:PathStage): first point of the GPX of the stage that starts there;
# Lucca is the last point of stage 11, Montalto the last point of variant 4B.
STOPS = [("mantovaStage", WALKING[0], 0), ("sanBenedettoStage", WALKING[1], 0),
         ("guastallaStage", WALKING[2], 0), ("reggioEmiliaStage", WALKING[3], 0),
         ("canossaStage", WALKING[4], 0), ("carpinetiStage", WALKING[5], 0),
         ("toanoStage", WALKING[6], 0), ("gazzanoStage", WALKING[7], 0),
         ("sanPellegrinoStage", WALKING[8], 0), ("bargaStage", WALKING[9], 0),
         ("borgoAMozzanoStage", WALKING[10], 0), ("luccaStage", WALKING[10], -1),
         ("montaltoStage", VARIANTS["vmvsVariant4B5B"][1][0], -1)]

# On the site, stage 04 links the same track under a dated file name.
SITE_NAME = {
    "Via-Matildica-2026-Tappa-04-Reggio-Emilia-Canossa.gpx":
        "2026-06-22_2073125874_Via-Matildica-2026-Tappa-04-Reggio-Emilia-Canossa.gpx",
}


def read_points(path):
    text = path.read_text(encoding="utf-8")
    pts = [(float(lon), float(lat)) for lat, lon in
           re.findall(r'<trkpt[^>]*\blat="([-0-9.]+)"[^>]*\blon="([-0-9.]+)"', text)]
    pts += [(float(lon), float(lat)) for lon, lat in
            re.findall(r'<trkpt[^>]*\blon="([-0-9.]+)"[^>]*\blat="([-0-9.]+)"', text)]
    if len(pts) < 2:
        raise ValueError(f"{path.name}: no track points")
    return pts


def simplified(path):
    line = LineString(read_points(path)).simplify(TOLERANCE, preserve_topology=False)
    return "(" + ", ".join(f"{x:.{DECIMALS}f} {y:.{DECIMALS}f}" for x, y in line.coords) + ")"


def point(path, index):
    x, y = read_points(path)[index]
    return f"POINT({x:.{DECIMALS}f} {y:.{DECIMALS}f})"


def sources(names):
    return " ,\n        ".join(f"<{BASE}{SITE_NAME.get(n, n)}>" for n in names)


def main(folder):
    folder = pathlib.Path(folder)
    walking = "MULTILINESTRING(" + ", ".join(simplified(folder / n) for n in WALKING) + ")"
    cycling = "LINESTRING" + simplified(folder / CYCLING[0])
    extra = []
    for name, (label, files) in VARIANTS.items():
        wkt = ("MULTILINESTRING(" + ", ".join(simplified(folder / n) for n in files) + ")"
               if len(files) > 1 else "LINESTRING" + simplified(folder / files[0]))
        extra.append(f'''pcam:{name} geo:hasGeometry pcam:{name}Track .

pcam:{name}Track
    a geo:Geometry ;
    rdfs:comment "{label}. Simplified from the official GPX track (Douglas-Peucker, tolerance {TOLERANCE} degrees)."@en ;
    dcterms:source {sources(files)} ;
    dcterms:rightsHolder "Associazione Via Matildica del Volto Santo" ;
    dcterms:rights "{RIGHTS}"@en ;
    geo:asWKT "{wkt}"^^geo:wktLiteral .
''')
    for name, f, i in STOPS:
        extra.append(f'''pcam:{name} clv:hasGeometry pcam:{name}Point .
pcam:{name}Point
    a clv:Geometry ;
    rdfs:comment "{"End" if i == -1 else "Start"} point of the official GPX track {SITE_NAME.get(f, f)}."@en ;
    dcterms:source <{BASE}{SITE_NAME.get(f, f)}> ;
    geo:asWKT "{point(folder / f, i)}"^^geo:wktLiteral .
''')
    OUT.write_text(f'''@prefix pcam:    <https://w3id.org/pcam/> .
@prefix geo:     <http://www.opengis.net/ont/geosparql#> .
@prefix clv:     <https://w3id.org/italia/onto/CLV/> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix rdfs:    <http://www.w3.org/2000/01/rdf-schema#> .

# =====================================================================
#  Track and stop geometries of the Via Matildica del Volto Santo
#  GENERATED by scripts/gpx_to_wkt.py from the official GPX tracks of
#  the Associazione Via Matildica del Volto Santo (www.viamatildica.it).
#  Simplified (Douglas-Peucker, tolerance {TOLERANCE} degrees, {DECIMALS} decimals,
#  WGS84 lon/lat). Do not edit by hand.
# =====================================================================

pcam:vmvsMainPathway geo:hasGeometry pcam:vmvsMainPathwayTrack .

pcam:vmvsMainPathwayTrack
    a geo:Geometry ;
    rdfs:comment "Main walking pathway, stages 1-11, one line per stage. Simplified from the official GPX tracks (Douglas-Peucker, tolerance {TOLERANCE} degrees)."@en ;
    dcterms:source {sources(WALKING)} ;
    dcterms:rightsHolder "Associazione Via Matildica del Volto Santo" ;
    dcterms:rights "{RIGHTS}"@en ;
    geo:asWKT "{walking}"^^geo:wktLiteral .

pcam:vmvsCyclingPathway geo:hasGeometry pcam:vmvsCyclingPathwayTrack .

pcam:vmvsCyclingPathwayTrack
    a geo:Geometry ;
    rdfs:comment "Cycle-touring route (Cicloturismo). Simplified from the official GPX track (Douglas-Peucker, tolerance {TOLERANCE} degrees)."@en ;
    dcterms:source {sources(CYCLING)} ;
    dcterms:rightsHolder "Associazione Via Matildica del Volto Santo" ;
    dcterms:rights "{RIGHTS}"@en ;
    geo:asWKT "{cycling}"^^geo:wktLiteral .

# --- Walking variants (route:hasAltRoute in vmvs.ttl) -------------------
''' + "\n".join(extra[:len(VARIANTS)]) + '''
# --- Stops: point geometries from the GPX tracks ------------------------
''' + "\n".join(extra[len(VARIANTS):]), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
