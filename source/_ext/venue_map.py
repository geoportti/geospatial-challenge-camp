"""Sphinx directive for an interactive Leaflet venue map.

Usage in an .rst file::

    .. venue-map::
       :name: University of Helsinki – Main Building
       :address: Fabianinkatu 33, 00170 Helsinki
       :lat: 60.169490
       :lon: 24.949412
       :zoom: 16          (optional, default 16)

Leaflet and the map script/CSS are only loaded on pages that use the directive.
"""
from html import escape

from docutils import nodes
from docutils.parsers.rst import Directive, directives

MARKER_CLASS = "gcc-venue-map"


class VenueMapDirective(Directive):
    has_content = False
    option_spec = {
        "name": directives.unchanged_required,
        "address": directives.unchanged_required,
        "lat": float,
        "lon": float,
        "zoom": directives.nonnegative_int,
    }

    def run(self):
        missing = [k for k in ("name", "address", "lat", "lon") if k not in self.options]
        if missing:
            raise self.error(f"venue-map is missing option(s): {', '.join(missing)}")

        o = self.options
        attrs = {
            "data-name": o["name"],
            "data-address": o["address"],
            "data-lat": o["lat"],
            "data-lon": o["lon"],
            "data-zoom": o.get("zoom", 16),
        }
        attr_str = " ".join(f'{k}="{escape(str(v), quote=True)}"' for k, v in attrs.items())
        html = f'<hr>\n<div class="{MARKER_CLASS}" {attr_str}></div>\n<hr>\n'
        return [nodes.raw("", html, format="html")]


def _add_assets(app, pagename, templatename, context, doctree):
    if doctree is None:
        return
    uses_map = any(MARKER_CLASS in n.astext() for n in doctree.findall(nodes.raw))
    if not uses_map:
        return
    app.add_css_file("https://unpkg.com/leaflet@1.9.4/dist/leaflet.css")
    app.add_css_file("css/venue-map.css")
    app.add_js_file("https://unpkg.com/leaflet@1.9.4/dist/leaflet.js", priority=500)
    app.add_js_file("js/venue-map.js", priority=510)


def setup(app):
    app.add_directive("venue-map", VenueMapDirective)
    app.connect("html-page-context", _add_assets)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
