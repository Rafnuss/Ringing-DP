"""Build the website figures from the table schemas.

    uv run --with shapely --with pyshp python scripts/build_figures.py [ne_110m_admin_0_countries.shp]

Writes:

- _includes/schema-diagram.svg: the tables, their key fields and the links between
  them, drawn from the *-table-schema.json files;
- _includes/scheme-map.svg (only when the Natural Earth 1:110m countries shapefile is
  given): a world map of the ringing schemes, coloured by code system.

Both are included in pages with {% include ... %}, so their links go through Jekyll.
Rerun after changing a schema or the scheme regions below.
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ schema diagram

# Table boxes: position (x, y) and the fields shown besides keys and required fields.
LAYOUT = {
    "sites": (20, 40, ["latitude", "longitude", "coordinate_uncertainty", "geometry"]),
    "sessions": (250, 40, ["catching_method", "net_count", "net_length"]),
    "captures": (480, 40, ["datetime", "life_stage", "calendar_year", "sex", "wing", "mass",
                           "fat_score", "primary_moult", "marks", "code_system"]),
    "taxa": (750, 40, ["vernacular_name"]),
    "nets": (20, 330, ["length", "height"]),
    "reports": (250, 290, ["latitude", "longitude", "vitality", "circumstances"]),
    "measurements": (750, 170, []),
    "ringers": (750, 330, ["name", "orcid"]),
}
DIRECTORIES = {"taxa", "nets", "ringers", "measurements"}
W, ROW, HEAD = 200, 19, 30


def table_fields(schema, extra):
    keys = set(schema.get("primaryKey", []))
    fks = {f for fk in schema.get("foreignKeys", []) for f in fk["fields"]}
    shown = []
    for f in schema["fields"]:
        name = f["name"]
        required = f.get("constraints", {}).get("required", False)
        link = name in fks or "links_to" in f
        if name in keys or required or link or name in extra:
            shown.append((name, name in keys, required, link))
    return shown, len(schema["fields"]) - len(shown)


def schema_diagram():
    schemas = {n: json.loads((ROOT / f"{n}-table-schema.json").read_text()) for n in LAYOUT}
    boxes, rows_at = [], {}
    height = 0
    for name, (x, y, extra) in LAYOUT.items():
        fields, more = table_fields(schemas[name], extra)
        h = HEAD + ROW * (len(fields) + (1 if more else 0)) + 8
        height = max(height, y + h)
        cls = "tbl optional" if name in DIRECTORIES else "tbl"
        title = f"{name}.csv"
        parts = [f'<g class="{cls}"><a href="{{{{ \'/tables/{name}/\' | relative_url }}}}">',
                 f'<rect x="{x}" y="{y}" width="{W}" height="{h}" rx="6"/>',
                 f'<rect class="head" x="{x}" y="{y}" width="{W}" height="{HEAD - 6}" rx="6"/>',
                 f'<text class="title" x="{x + 10}" y="{y + 17}">{escape(title)}</text></a>']
        for i, (field, key, required, link) in enumerate(fields):
            fy = y + HEAD + ROW * i + 12
            rows_at[(name, field)] = (x, fy - 4)
            mark = "🔑 " if key else ""
            star = "*" if required and not key else ""
            parts.append(
                f'<a href="{{{{ \'/tables/{name}/#{field}\' | relative_url }}}}">'
                f'<text class="field{" key" if key else ""}{" link" if link else ""}" x="{x + 10}" y="{fy}">'
                f'{mark}{escape(field)}{star}</text></a>')
        if more:
            fy = y + HEAD + ROW * len(fields) + 12
            parts.append(f'<text class="more" x="{x + 10}" y="{fy}">+ {more} more fields</text>')
        parts.append("</g>")
        boxes.append("".join(parts))

    def edge(src, field, dst, dst_field, dashed):
        (sx, sy), (dx, dy) = rows_at[(src, field)], rows_at[(dst, dst_field)]
        x1 = sx + W if dx > sx else sx
        x2 = dx if dx > sx else dx + W
        if dx == sx:  # same column (nets -> sites): go around the left side
            x1 = x2 = sx
            mid = sx - 14
            return (f'<path class="edge{" dashed" if dashed else ""}" '
                    f'd="M{x1},{sy} H{mid} V{dy} H{x2}" marker-end="url(#arrow)"/>')
        mid = (x1 + x2) / 2
        return (f'<path class="edge{" dashed" if dashed else ""}" '
                f'd="M{x1},{sy} C{mid},{sy} {mid},{dy} {x2},{dy}" marker-end="url(#arrow)"/>')

    edges = []
    for name, schema in schemas.items():
        for fk in schema.get("foreignKeys", []):
            ref = fk["reference"]
            edges.append(edge(name, fk["fields"][0], ref["resource"], ref["fields"][0], False))
        for f in schema["fields"]:
            link = f.get("links_to")
            if link:
                edges.append(edge(name, f["name"], link["resource"], link["field"], True))

    legend_y = height + 26
    svg = f'''<svg class="schema-diagram" viewBox="-10 0 980 {legend_y + 14}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ringing DP tables and the links between them">
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
<style>
.schema-diagram text {{ font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 12.5px; fill: #333; }}
.schema-diagram .tbl rect {{ fill: #fffdf8; stroke: #5b4a2f; stroke-width: 1.2; }}
.schema-diagram .tbl rect.head {{ fill: #5b4a2f; }}
.schema-diagram .tbl.optional rect {{ stroke-dasharray: 5 3; fill: #fbfbfb; }}
.schema-diagram .tbl.optional rect.head {{ fill: #8a7a5c; }}
.schema-diagram .title {{ fill: #fff; font-weight: 600; font-size: 13.5px; }}
.schema-diagram .field {{ font-family: SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; }}
.schema-diagram .field.key {{ font-weight: 700; }}
.schema-diagram .field.link {{ fill: #0b6e8a; }}
.schema-diagram .more {{ fill: #888; font-style: italic; font-size: 11.5px; }}
.schema-diagram a:hover text {{ text-decoration: underline; }}
.schema-diagram .edge {{ fill: none; stroke: #c9a54a; stroke-width: 1.6; }}
.schema-diagram .edge.dashed {{ stroke-dasharray: 5 4; }}
.schema-diagram marker path {{ fill: #c9a54a; }}
</style>
{"".join(edges)}
{"".join(boxes)}
<text x="20" y="{legend_y}" class="more">🔑 primary key · * required · blue: link to another table · dashed: directory or conditional link</text>
</svg>
'''
    (ROOT / "_includes" / "schema-diagram.svg").write_text(svg)
    print("wrote _includes/schema-diagram.svg")


# ------------------------------------------------------------------ scheme map

# Countries coloured per code system. Regions are indicative: a scheme's exact
# coverage is on its page. `scheme` is the id in _data/schemes.yml (the link opens
# the site for that scheme); `page` is used when there is no scheme view yet.
REGIONS = [
    {"label": "EURING (European schemes)", "colour": "#2f6f8f", "scheme": "euring", "page": "/schemes/euring/",
     "continent": "Europe"},
    {"label": "AFRING: SAFRING and RSEA", "colour": "#c9a54a", "scheme": "safring", "page": "/schemes/afring/",
     "continent": "Africa"},
    {"label": "North America (BBL, BBO)", "colour": "#7a5c8a", "scheme": "bbl", "page": "/schemes/north-america/",
     "countries": ["USA", "CAN"]},
    {"label": "Australia (ABBBS)", "colour": "#b0603e", "scheme": "abbbs", "page": "/schemes/abbbs/",
     "countries": ["AUS"]},
    {"label": "Documented, not yet translated", "colour": "#8fa79a", "scheme": None, "page": "/schemes/other/",
     "countries": ["NZL", "JPN", "BRA", "IND", "CHN"]},
]


def scheme_map(shapefile, out):
    import shapefile as shp  # pyshp
    from shapely.geometry import shape

    k, lat_top, lat_bottom = 2.6, 84, -57
    width, height = 360 * k, (lat_top - lat_bottom) * k

    def project(lon, lat):
        return round((lon + 180) * k, 1), round((lat_top - lat) * k, 1)

    def path(geom):
        polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
        d = []
        for poly in polys:
            pts = [project(x, y) for x, y in poly.exterior.coords]
            d.append("M" + " L".join(f"{x},{y}" for x, y in pts) + "Z")
        return "".join(d)

    reader = shp.Reader(str(shapefile))
    names = [f[0] for f in reader.fields[1:]]
    groups = {i: [] for i in range(len(REGIONS))}
    base = []
    for rec, sh in zip(reader.records(), reader.shapes()):
        r = dict(zip(names, rec))
        if r["CONTINENT"] == "Antarctica":
            continue
        geom = shape(sh.__geo_interface__).simplify(0.2, preserve_topology=True)
        hit = None
        for i, reg in enumerate(REGIONS):
            if reg.get("continent") == r["CONTINENT"] or r["ADM0_A3"] in reg.get("countries", []):
                hit = i
                break
        (groups[hit] if hit is not None else base).append((r["NAME"], path(geom)))

    def href(reg):
        page = reg["page"] + (f"?scheme={reg['scheme']}#scheme-{reg['scheme']}" if reg["scheme"] else "")
        return "{{ '" + reg["page"] + "' | relative_url }}" + page[len(reg["page"]):]

    parts = [f'<path class="land" d="{d}"><title>{escape(n)}</title></path>' for n, d in base]
    for i, reg in enumerate(REGIONS):
        parts.append(f'<a href="{href(reg)}"><g class="region" fill="{reg["colour"]}">'
                     + "".join(f'<path d="{d}"><title>{escape(n)}: {escape(reg["label"])}</title></path>'
                               for n, d in groups[i]) + "</g></a>")
    legend = []
    for i, reg in enumerate(REGIONS):
        y = height - 20 - 22 * (len(REGIONS) - 1 - i)
        legend.append(f'<a href="{href(reg)}"><rect x="14" y="{y - 12}" width="16" height="14" rx="3" fill="{reg["colour"]}"/>'
                      f'<text x="38" y="{y}">{escape(reg["label"])}</text></a>')
    svg = f'''<svg class="scheme-map" viewBox="0 0 {width:.0f} {height:.0f}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ringing schemes of the world, coloured by data format">
<style>
.scheme-map .land {{ fill: #e8e4da; stroke: #fff; stroke-width: 0.6; }}
.scheme-map .region path {{ stroke: #fff; stroke-width: 0.6; }}
.scheme-map a:hover .region path, .scheme-map a:hover rect {{ opacity: 0.8; }}
.scheme-map text {{ font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 15px; fill: #333; }}
</style>
{"".join(parts)}
{"".join(legend)}
</svg>
'''
    out.write_text(svg)
    print(f"wrote {out.relative_to(ROOT)} ({len(svg) // 1024} KB)")


if __name__ == "__main__":
    schema_diagram()
    if len(sys.argv) > 1:
        scheme_map(Path(sys.argv[1]), ROOT / "_includes" / "scheme-map.svg")
