#!/usr/bin/env python3
"""Validation pipeline for the pcam: application profile.

Steps
  1. Well-formedness of every Turtle file in the repository.
  2. Annotation policy for pcam: terms (labels, comments, isDefinedBy, CQ links).
  3. Namespace policy: no term is created outside pcam:.
  4. Reasoner: HermiT consistency and unsatisfiable classes on the import
     closure plus the case-study data and the test fixture.
  5. SHACL: the profile shapes against VMVS data and the test fixture.
  6. SPARQL: one query per competency question, compared with expected rows.
  7. GeoSPARQL: the spatial competency questions (CQp7.x), run with Apache Jena
     GeoSPARQL (tests/geosparql), because rdflib has no spatial functions.

Imports are resolved through ontology/latest/catalog-v001.xml to the official release files on
GitHub (ICCD-MiBACT/ArCo and italia/daf-ontologie-vocabolari-controllati), kept
as local copies in ontology/latest/imports/ (refresh with scripts/update_imports.py). Exit code is non-zero if any step fails.
"""
import json
import re
import pathlib
import sys

import rdflib
from rdflib import OWL, RDF, RDFS, Namespace

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "imports"
ONTOLOGY = ROOT / "ontology" / "latest" / "pcam.ttl"
SHAPES = ROOT / "shapes" / "pcam-shapes.ttl"
DATA = [ROOT / "instance-data" / "vmvs" / "vmvs.ttl", ROOT / "instance-data" / "vmvs" / "vmvs-tracks.ttl",
        ROOT / "instance-data" / "disertori" / "disertori.ttl", ROOT / "instance-data" / "disertori" / "disertori-track.ttl",
        ROOT / "instance-data" / "vmvs" / "vmvs-municipalities.ttl",
        ROOT / "instance-data" / "disertori" / "disertori-municipalities.ttl",
        ROOT / "external-data" / "istat-inner-areas-2021-2027.ttl", ROOT / "external-data" / "istat-population.ttl",
        ROOT / "external-data" / "eu-gi-production-areas.ttl",
        ROOT / "tests" / "fixtures" / "cq-fixture.ttl"]
CQ_DIR = ROOT / "tests" / "cq"
INVALID = ROOT / "tests" / "fixtures" / "invalid-fixture.ttl"
EXPECTED_INVALID_VIOLATIONS = 13
GEO_DIR = ROOT / "tests" / "geosparql"
GEO_LIB = ROOT / ".cache" / "geosparql-lib"

PCAM = Namespace("https://w3id.org/pcam/")
PCAM_ONTOLOGY = rdflib.URIRef("https://w3id.org/pcam")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")

# The Protégé catalog is the single mapping from import IRIs to files, so CI also tests
# that the catalog shipped with the ontology resolves the whole import closure.
CATALOG = ROOT / "ontology" / "latest" / "catalog-v001.xml"


def read_catalog(path):
    import xml.etree.ElementTree as ET
    ns = {"c": "urn:oasis:names:tc:entity:xmlns:1.0:catalog"}
    return {u.get("name"): u.get("uri") for u in ET.parse(path).getroot().iterfind(".//c:uri", ns)}


IMPORT_CATALOG = read_catalog(CATALOG)

# Namespaces where pcam: must not create terms (project instructions, section 5).
FORBIDDEN = ["https://w3id.org/italia/onto/", "https://w3id.org/arco/ontology/", "http://dati.beniculturali.it/cis/"]
# External terms that pcam.ttl may declare (typing only) because they are used as range.
ALLOWED_EXTERNAL_DECLARATIONS = {rdflib.URIRef("https://schema.org/Audience")}

failures = []


def step(name):
    print(f"\n== {name}")


def fail(msg):
    failures.append(msg)
    print(f"  FAIL {msg}")


def canonical(iri):
    """Fold version IRIs (e.g. .../CLV/1.0) onto the module IRI they map to in the catalog."""
    url = IMPORT_CATALOG.get(iri)
    for name, u in IMPORT_CATALOG.items():
        if u == url and not re.search(r"/\d+(\.\d+)*$", name):
            return name
    return iri


def fetch(iri):
    url = IMPORT_CATALOG.get(iri)
    if url is None:
        raise KeyError(f"no catalog entry for import {iri}")
    path = (CATALOG.parent / url).resolve()
    if not path.exists():
        raise FileNotFoundError(f"catalog maps {iri} to missing file {path}")
    return path


def closure_files(graph):
    seen, todo, files = set(), [str(o) for o in graph.objects(None, OWL.imports)], []
    while todo:
        iri = todo.pop()
        iri = canonical(iri)
        if iri in seen or iri.startswith("https://w3id.org/pcam"):
            continue
        seen.add(iri)
        path = fetch(iri)
        g = rdflib.Graph().parse(path, format="xml")
        files.append((iri, path))
        todo.extend(str(o) for o in g.objects(None, OWL.imports))
    return files


def main():
    # 1. Well-formedness ------------------------------------------------
    step("1. Well-formedness (Turtle)")
    graphs = {}
    for ttl in sorted(ROOT.rglob("*.ttl")):
        if ".cache" in ttl.parts:
            continue
        try:
            graphs[ttl] = rdflib.Graph().parse(ttl, format="turtle")
            print(f"  ok   {ttl.relative_to(ROOT)} ({len(graphs[ttl])} triples)")
        except Exception as exc:  # noqa: BLE001
            fail(f"{ttl.relative_to(ROOT)}: {exc}")
    if failures:
        return
    onto = graphs[ONTOLOGY]

    # 2. Annotation policy ---------------------------------------------
    step("2. Annotation policy for pcam: terms")
    kinds = (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty, OWL.NamedIndividual)
    terms = sorted({s for k in kinds for s in onto.subjects(RDF.type, k) if str(s).startswith(str(PCAM))})
    for t in terms:
        for prop in (RDFS.label, RDFS.comment):
            langs = {o.language for o in onto.objects(t, prop)}
            for lang in ("en", "it"):
                if lang not in langs:
                    fail(f"{t.n3(onto.namespace_manager)} lacks {prop.n3(onto.namespace_manager)}@{lang}")
        if (t, RDFS.isDefinedBy, PCAM_ONTOLOGY) not in onto:
            fail(f"{t.n3(onto.namespace_manager)} lacks rdfs:isDefinedBy")
    for k in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty):
        for t in onto.subjects(RDF.type, k):
            if str(t).startswith(str(PCAM)) and not list(onto.objects(t, PCAM.competencyQuestion)):
                fail(f"{t.n3(onto.namespace_manager)} is not linked to a competency question")
    for p in (OWL.versionInfo, OWL.versionIRI, OWL.imports):
        if not list(onto.objects(PCAM_ONTOLOGY, p)):
            fail(f"ontology header lacks {p}")
    for p in ("creator", "license", "modified"):
        if not list(onto.objects(PCAM_ONTOLOGY, rdflib.URIRef("http://purl.org/dc/terms/" + p))):
            fail(f"ontology header lacks dcterms:{p}")
    print(f"  checked {len(terms)} pcam: terms")

    # 3. Namespace policy ----------------------------------------------
    step("3. Namespace policy")
    decl = (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty, RDFS.Class, RDF.Property)
    for path, g in graphs.items():
        for k in decl:
            for s in g.subjects(RDF.type, k):
                if any(str(s).startswith(ns) for ns in FORBIDDEN) or (
                        not str(s).startswith(str(PCAM)) and s not in ALLOWED_EXTERNAL_DECLARATIONS
                        and path in (ONTOLOGY, *DATA, INVALID)):
                    fail(f"{path.relative_to(ROOT)} declares external term {s}")
        for s, p, o in g.triples((None, RDFS.subClassOf, None)):
            if not str(s).startswith(str(PCAM)):
                fail(f"{path.relative_to(ROOT)} adds an axiom to external class {s}")
        for p in (RDFS.domain, RDFS.range, RDFS.subPropertyOf, OWL.inverseOf):
            for s in g.subjects(p, None):
                if not str(s).startswith(str(PCAM)):
                    fail(f"{path.relative_to(ROOT)} adds {p} to external property {s}")
    print("  ok" if not failures else "")

    # Import closure ---------------------------------------------------
    step("Import closure")
    files = closure_files(onto)
    for iri, path in files:
        print(f"  {iri}")
    tbox = rdflib.Graph()
    for _, path in files:
        tbox.parse(path, format="xml")
    tbox += onto

    # 4. Reasoner ------------------------------------------------------
    step("4. Reasoner (HermiT via owlready2)")
    run_hermit(tbox, graphs)

    # 5. SHACL -----------------------------------------------------------
    step("5. SHACL")
    from pyshacl import validate
    shapes = graphs[SHAPES]
    # sh:class needs the class hierarchy only; passing the whole closure makes pyshacl very slow.
    hierarchy = rdflib.Graph()
    for t in tbox.triples((None, RDFS.subClassOf, None)):
        if isinstance(t[2], rdflib.URIRef):
            hierarchy.add(t)
    for t in tbox.triples((None, RDF.type, None)):
        if not isinstance(t[0], rdflib.BNode):
            hierarchy.add(t)
    for d in DATA:
        conforms, _, text = validate(graphs[d], shacl_graph=shapes, ont_graph=hierarchy,
                                     inference="none", allow_warnings=True)
        print(f"  {d.relative_to(ROOT)}: {'conforms' if conforms else 'DOES NOT CONFORM'}")
        if not conforms:
            fail(f"SHACL: {d.relative_to(ROOT)}")
            print(text)
        elif "Severity: sh:Warning" in text:
            print("    warnings:\n" + "\n".join("    " + l for l in text.splitlines() if "Message" in l))
    conforms, _, text = validate(graphs[INVALID], shacl_graph=shapes, ont_graph=hierarchy,
                                 inference="none", allow_warnings=True)
    n = text.count("Severity: sh:Violation")
    print(f"  {INVALID.relative_to(ROOT)}: {'conforms (WRONG)' if conforms else f'rejected as expected, {n} violations'}")
    if conforms or n < EXPECTED_INVALID_VIOLATIONS:
        fail(f"SHACL negative test: expected at least {EXPECTED_INVALID_VIOLATIONS} violations, got {n}")

    # 6. SPARQL competency-question tests ------------------------------
    step("6. SPARQL competency-question tests")
    kb = rdflib.Graph()
    kb += tbox
    for d in DATA:
        kb += graphs[d]
    expected = json.loads((CQ_DIR / "expected.json").read_text())
    for rq in sorted(CQ_DIR.glob("*.rq")):
        cq = rq.stem
        rows = kb.query(rq.read_text())
        got = sorted([[shorten(kb, v) for v in r] for r in rows])
        exp = sorted(expected.get(cq, []))
        if got == exp:
            print(f"  ok   {cq} ({len(got)} rows)")
        else:
            fail(f"{cq}: expected {exp}, got {got}")
    missing = set(expected) - {p.stem for p in CQ_DIR.glob("*.rq")}
    if missing:
        fail(f"expected results without a query: {sorted(missing)}")

    # 7. GeoSPARQL competency-question tests ---------------------------
    step("7. GeoSPARQL competency-question tests (Apache Jena)")
    run_geosparql(kb)


def run_geosparql(kb):
    """Run tests/geosparql/cq/*.rq with Apache Jena GeoSPARQL on the data files.

    Only the data (VMVS and fixture) are loaded: the spatial queries use asserted
    types and need no reasoning.
    """
    import subprocess
    if not any(GEO_LIB.glob("jena-geosparql-*.jar")):
        res = subprocess.run(["mvn", "-q", "-f", str(GEO_DIR / "pom.xml"), "dependency:copy-dependencies",
                              f"-DoutputDirectory={GEO_LIB}"], capture_output=True, text=True)
        if res.returncode != 0:
            fail(f"GeoSPARQL: could not download Apache Jena\n{(res.stdout + res.stderr)[-2000:]}")
            return
    expected = json.loads((GEO_DIR / "cq" / "expected.json").read_text())
    queries = sorted((GEO_DIR / "cq").glob("*.rq"))
    for rq in queries:
        cq = rq.stem
        res = subprocess.run(["java", "-cp", f"{GEO_LIB}/*", str(GEO_DIR / "RunGeoSparql.java"), str(rq),
                              *[str(d) for d in DATA]], capture_output=True, text=True)
        try:
            out = json.loads(res.stdout)
        except json.JSONDecodeError:
            fail(f"{cq}: Jena failed\n{res.stderr[-2000:]}")
            continue
        names = out["head"]["vars"]
        got = sorted([[shorten(kb, rdflib.URIRef(b[v]["value"]) if b[v]["type"] == "uri" else rdflib.Literal(b[v]["value"]))
                       if v in b else None for v in names] for b in out["results"]["bindings"]])
        exp = sorted(expected.get(cq, []))
        if got == exp:
            print(f"  ok   {cq} ({len(got)} rows)")
        else:
            fail(f"{cq}: expected {exp}, got {got}")
    missing = set(expected) - {p.stem for p in queries}
    if missing:
        fail(f"expected results without a query: {sorted(missing)}")


def shorten(g, v):
    if v is None:
        return None
    if isinstance(v, rdflib.Literal):
        return str(v)
    return str(v).replace("https://w3id.org/pcam/", "pcam:").replace(
        "https://example.org/pcam-test/", "ex:").replace(
        "https://w3id.org/arco/ontology/context-description/", "a-cd:").replace(
        "https://w3id.org/arco/ontology/denotative-description/", "a-dd:").replace(
        "https://w3id.org/italia/controlled-vocabulary/classifications-for-public-services/channel/", "channel:").replace(
        "https://w3id.org/italia/onto/AtlasOfPaths/", "aop:").replace(
        "https://w3id.org/arco/ontology/arco/", "arco:").replace(
        "https://w3id.org/italia/controlled-vocabulary/territorial-classifications/cities/", "city:")


def run_hermit(tbox, graphs):
    """Run the HermiT command line bundled with owlready2.

    --ignoreUnsupportedDatatypes is needed because imported OntoPiA/ArCo modules
    use xsd:date, which is outside the OWL 2 datatype map; HermiT then ignores
    axioms on that datatype only.
    """
    import subprocess
    import owlready2
    hermit = pathlib.Path(owlready2.__file__).parent / "hermit"
    cp = f"{hermit}:{hermit / 'HermiT.jar'}"
    tmp = ROOT / ".cache" / "reasoner"
    tmp.mkdir(parents=True, exist_ok=True)
    for label, extra in (("ontology + imports + VMVS data + fixture", DATA),):
        g = rdflib.Graph()
        g += tbox
        for d in extra:
            g += graphs[d]
        g.remove((None, OWL.imports, None))
        f = tmp / "merged.owl"
        g.serialize(f, format="xml")
        cmd = ["java", "-Xmx4g", "-cp", cp, "org.semanticweb.HermiT.cli.CommandLine",
               "--ignoreUnsupportedDatatypes", "-k", "-U", f.as_uri()]
        res = subprocess.run(cmd, capture_output=True, text=True)
        out = res.stdout + res.stderr
        if res.returncode != 0 or "owl#Thing is satisfiable" not in res.stdout:
            fail(f"HermiT ({label}): exit {res.returncode}\n{out[-2000:]}")
            continue
        unsat = sorted({l.strip().strip("<>") for l in res.stdout.splitlines()
                        if l.startswith("\t") and l.strip() != "owl:Nothing"})
        own = [c for c in unsat if c.startswith(str(PCAM))]
        print(f"  {label}: consistent (owl:Thing is satisfiable)")
        print(f"    unsatisfiable classes: {len(unsat)}, of which pcam: {len(own)}")
        for c in unsat:
            print(f"      {c}  (pre-existing in the imported modules)" if c not in own else f"      {c}")
        if own:
            fail(f"HermiT: unsatisfiable pcam: classes {own}")


if __name__ == "__main__":
    main()
    print("\n" + ("FAILED: %d problem(s)" % len(failures) if failures else "ALL CHECKS PASSED"))
    sys.exit(1 if failures else 0)
