#!/usr/bin/env python3
"""Builds scenario-philippines.html from the scenario content file.

The layout lives here; every Philippines sentence lives in
scenario_philippines_content.py. A future scenario needs a new content file, a
new claims file and a new SVG, and no change to this layout beyond its anchors.

Head, navigation and footer come from zxlib, so they cannot drift from the rest
of the site. The page adds exactly two files of its own: assets/scenario.css and
assets/scenario.js.
"""
import json
import os
import sys

BUILD = "/Users/grants/Projects/zero-x-impact-site-v2/_build"
sys.path.insert(0, BUILD)
from zxlib import FONTS, FOOTER, nav, fix_footer_logo, statusline, SITE  # noqa: E402
import scenario_philippines_content as C  # noqa: E402
from scenario_philippines_claims import CLAIMS  # noqa: E402

PAGE = "scenario-philippines.html"
# This page sits under Scenarios, so that nav item is the current section.
NAV_ACTIVE = "scenarios.html"
DESC = ("What Jenja could mean for a small island in the Philippines, explored place by place. "
        "A scenario, not a project.")
TITLE = "The Philippines | Zero-X Impact"

# Where each hotspot sits on the illustration, as a percentage of the frame.
HOTSPOTS = {
    "diesel-plant": (16, 76), "houses": (52, 44), "rice-fields": (20, 28), "rice-mill": (12, 72),
    "coconut-grove": (14, 54), "village-dump": (66, 60), "river-mouth": (72, 78), "harbour": (82, 38),
    "horizon": (48, 5), "jenja-unit": (18, 71),
}

# figure, count target, prefix, suffix - the final value is in the HTML
NUMSPEC = [
    (7600, "", "+"), (70, "", " areas"), (70, "~", "%"), (163, "", " million"), (40, "~", "%"),
]


def svg():
    with open(os.path.join(BUILD, "svg", "scenario-philippines.svg"), encoding="utf-8") as f:
        return f.read().strip()


def source_map():
    """Which sources each marker on this page opens, as ids and numbers only.

    Deliberately holds no page text: the marker pass rewrites every occurrence of
    a claim's text, so embedding claim text in a JSON block would inject marker
    markup into it and break the JSON. The quote and citation are read from the
    sources list already on the page.
    """
    out = {}
    for cid, _text, srcs in CLAIMS:
        out[cid] = list(srcs)
    return out


# ---------------------------------------------------------------- sections
def hero():
    story = " ".join('<span class="sc-sent">%s</span>' % s for s in C.STORY)
    return ('<section class="sec tight sc-hero">\n  <div class="wrap">\n'
            '    <div class="eyebrow">%s</div>\n'
            '    <h1>%s</h1>\n'
            '    %s\n'
            '    <p class="sc-title">%s</p>\n'
            '    <p class="sc-story">%s</p>\n'
            '    <p class="sc-question">%s</p>\n'
            '  </div>\n</section>'
            % (C.EYEBROW, C.PLACE, statusline(C.STATUS), C.TITLE, story, C.QUESTION))


def numbers():
    cells = []
    for (disp, line, target), (to, pre, suf) in zip(C.NUMBERS, NUMSPEC):
        cells.append(
            '      <button type="button" class="sc-num" data-target="%s" data-to="%d" '
            'data-prefix="%s" data-suffix="%s">\n'
            '        <span class="sc-numval">%s</span>\n'
            '        <span class="sc-numtxt">%s</span>\n'
            '      </button>' % (target, to, pre, suf, disp, line))
    return ('<section class="sec sc-numbers" id="numbers">\n  <div class="wrap">\n'
            '    <div class="sc-numgrid">\n%s\n    </div>\n  </div>\n</section>'
            % "\n".join(cells))


def hotspot_buttons():
    out = []
    for p in C.PLACES:
        x, y = HOTSPOTS[p["anchor"]]
        out.append(
            '        <button type="button" class="sc-hot" data-place="%s" style="--x:%d%%;--y:%d%%" '
            'aria-expanded="false" aria-controls="panel-%s">\n'
            '          <span class="sc-hotdot" aria-hidden="true"></span>\n'
            '          <span class="sc-hotlabel">%s</span>\n'
            '        </button>' % (p["anchor"], x, y, p["anchor"], p["label"]))
    x, y = HOTSPOTS["jenja-unit"]
    out.append(
        '        <button type="button" class="sc-hot sc-hot-jenja" data-place="jenja-unit" '
        'style="--x:%d%%;--y:%d%%" aria-expanded="false" aria-controls="panel-jenja-unit">\n'
        '          <span class="sc-hotdot" aria-hidden="true"></span>\n'
        '          <span class="sc-hotlabel">Jenja unit</span>\n'
        '        </button>' % (x, y))
    return "\n".join(out)


def panels():
    out = []
    for p in C.PLACES:
        today = "\n".join('        <p class="sc-bullet">%s</p>' % b for b in p["today"])
        if p.get("same_in_both_views"):
            body = ('      <div class="sc-panel-both">\n%s\n      </div>' % today)
        else:
            links = " ".join(
                '<a class="sc-plink" href="%s">See pathway %d &#8594;</a>'
                % (C.PATHWAYS[n - 1]["link"], n) for n in p["pathways"])
            jenja = "".join(
                '        <p class="sc-bullet">%s</p>' % C.PATHWAYS[n - 1]["with_jenja"] for n in p["pathways"])
            body = ('      <div class="sc-panel-today">\n%s\n      </div>\n'
                    '      <div class="sc-panel-jenja">\n%s\n        <p class="sc-panel-links">%s</p>\n      </div>'
                    % (today, jenja, links))
        out.append(
            '    <div class="sc-panel" id="panel-%s" hidden>\n'
            '      <div class="sc-panel-hd"><span class="sc-panel-icon" aria-hidden="true">%s</span>'
            '<h3 class="sc-panel-h">%s</h3>'
            '<button type="button" class="sc-panel-x" aria-label="Close">&#215;</button></div>\n'
            '%s'
            '%s\n    </div>' % (p["anchor"], p["icon"], p["label"], close_img(p["anchor"]), body))
    jenja = ('    <div class="sc-panel" id="panel-jenja-unit" hidden>\n'
             '      <div class="sc-panel-hd"><span class="sc-panel-icon" aria-hidden="true">&#9881;</span>'
             '<h3 class="sc-panel-h">Jenja unit</h3>'
             '<button type="button" class="sc-panel-x" aria-label="Close">&#215;</button></div>\n'
             '%s'
             '      <p class="sc-bullet">%s</p>\n'
             '      <p class="sc-panel-links"><a class="sc-plink" href="#can-jenja-take-it">'
             'Can Jenja take it? &#8594;</a></p>\n    </div>' % (jenja_unit_close_img(), C.JENJA_FUEL))
    return "\n".join(out + [jenja])


def plain_list():
    out = []
    for p in C.PLACES:
        today = "\n".join('        <p class="sc-bullet">%s</p>' % b for b in p["today"])
        out.append(
            '      <details class="sc-item">\n'
            '        <summary><span class="sc-item-icon" aria-hidden="true">%s</span>%s</summary>\n'
            '        <div class="sc-item-body">\n%s%s\n        </div>\n'
            '      </details>' % (p["icon"], p["label"], close_img(p["anchor"]), today))
    return "\n".join(out)


def overview_imgs():
    return ('        <div class="sc-photo">\n'
            '          <img class="sc-img sc-img-today" src="%s" alt="%s" width="2400" height="1350" decoding="async">\n'
            '          <img class="sc-img sc-img-jenja" src="%s" alt="%s" width="2400" height="1350" decoding="async">\n'
            '        </div>'
            % (C.OVERVIEW_TODAY["src"], C.OVERVIEW_TODAY["alt"],
               C.OVERVIEW_JENJA["src"], C.OVERVIEW_JENJA["alt"]))


def close_img(anchor):
    """The close-up shown at the top of a panel or list item, or '' for a place with none (Horizon)."""
    meta = C.CLOSE.get(anchor)
    if not meta:
        return ""
    return ('      <figure class="sc-closefig">\n'
            '        <img class="sc-close" src="%s" alt="%s" width="1600" height="900" loading="lazy" decoding="async">\n'
            '        <figcaption class="sc-close-cap">Illustrative visualisation</figcaption>\n'
            '      </figure>\n' % (meta["src"], meta["alt"]))


def jenja_unit_close_img():
    return ('      <figure class="sc-closefig">\n'
            '        <img class="sc-close" src="%s" alt="%s" width="1600" height="900" loading="lazy" decoding="async">\n'
            '        <figcaption class="sc-close-cap">Illustrative visualisation</figcaption>\n'
            '      </figure>\n' % (C.JENJA_UNIT_CLOSE["src"], C.JENJA_UNIT_CLOSE["alt"]))


def island():
    return ('<section class="sec sc-island" id="island">\n  <div class="wrap">\n'
            '    <h2 class="wide">%s</h2>\n'
            '    <p class="lede">%s</p>\n'
            '    <div class="sc-switch" role="group" aria-label="Choose the view">\n'
            '      <button type="button" class="sc-swbtn on" data-view="today" aria-pressed="true">Today</button>\n'
            '      <button type="button" class="sc-swbtn" data-view="jenja" aria-pressed="false">'
            'What could change with Jenja</button>\n'
            '    </div>\n'
            '    <figure class="sc-figure">\n'
            '      <div class="sc-stage" data-view="today">\n'
            '%s\n'
            '%s\n'
            '      </div>\n'
            '      <figcaption>%s</figcaption>\n'
            '    </figure>\n'
            '    <p class="sc-note sc-jenja-note">%s</p>\n'
            '    <div class="sc-panels">\n%s\n    </div>\n'
            '    <div class="sc-list">\n%s\n    </div>\n'
            '  </div>\n</section>'
            % (C.SITE_HEADING, C.SITE_TYPE, hotspot_buttons(), overview_imgs(), C.SVG_CAPTION,
               C.JENJA_LABEL_NOTE, panels(), plain_list()))


def cards():
    out = []
    for c in C.CARDS:
        out.append(
            '      <div class="sc-card" role="button" tabindex="0" aria-expanded="false">\n'
            '        <div class="sc-card-front">\n'
            '          <span class="sc-card-name">%s</span>\n'
            '          <span class="sc-card-hint">Flip &#8594;</span>\n'
            '        </div>\n'
            '        <div class="sc-card-back">\n'
            '          <span class="sc-card-verdict">%s</span>\n'
            '          <span class="sc-card-body">%s</span>\n'
            '          <span class="sc-card-note">%s</span>\n'
            '        </div>\n'
            '      </div>' % (c["name"], c["verdict"], c["body"], c["note"]))
    return ('<section class="sec sc-take" id="can-jenja-take-it">\n  <div class="wrap">\n'
            '    <h2 class="wide">Can Jenja take it?</h2>\n'
            '    <div class="sc-cardgrid">\n%s\n    </div>\n  </div>\n</section>' % "\n".join(out))


def pathway_tabs():
    tabs, panels_ = [], []
    for i, p in enumerate(C.PATHWAYS):
        sel = "true" if i == 0 else "false"
        tab = "0" if i == 0 else "-1"
        heading = "Pathway %d &middot; For %s &middot; %s" % (
            p["n"], "people" if p["n"] in (1, 2) else "the planet", p["tab"])
        tabs.append(
            '      <button type="button" class="sc-tab" role="tab" id="tab-p%d" aria-controls="tpanel-p%d" '
            'aria-selected="%s" tabindex="%s">%s</button>' % (p["n"], p["n"], sel, tab, heading))
        today = p["today"]
        if p["n"] == 5:
            today = "%s %s" % (today, C.P5_TODAY_MARKED)
        panels_.append(
            '    <div class="sc-tabpanel" role="tabpanel" id="tpanel-p%d" aria-labelledby="tab-p%d"%s>\n'
            '      <div class="sc-slider">\n'
            '        <input type="range" class="sc-range" min="0" max="1" step="1" value="0" '
            'aria-label="Slide from Today to With Jenja">\n'
            '        <div class="sc-slide">\n'
            '          <p class="sc-slide-today">%s</p>\n'
            '          <p class="sc-slide-jenja">%s</p>\n'
            '        </div>\n'
            '        <div class="sc-slide-ends"><span>Today</span><span>With Jenja</span></div>\n'
            '      </div>\n'
            '      <div class="sc-decides"><span class="sc-k">What decides it</span><p>%s</p></div>\n'
            '      <div class="sc-decides"><span class="sc-k">How strong the case is</span><p>%s</p></div>\n'
            '      <p class="sc-strengthlabel">%s</p>\n'
            '      <p class="sc-pathlink"><a class="btn ghost small" href="%s">Read the full pathway &#8594;</a></p>\n'
            '    </div>'
            % (p["n"], p["n"], "" if i == 0 else " hidden", today, p["with_jenja"],
               p["decides"], p["strength"], p["strength_label"], p["link"]))
    return ('<section class="sec sc-pathways" id="pathways">\n  <div class="wrap">\n'
            '    <h2 class="wide">The five pathways</h2>\n'
            '    <div class="sc-tabs" role="tablist" aria-label="The five pathways">\n%s\n    </div>\n'
            '%s\n  </div>\n</section>' % ("\n".join(tabs), "\n".join(panels_)))


def unknowns():
    out = "".join(
        '      <div class="sc-q">\n        <span class="sc-q-icon" aria-hidden="true">?</span>\n'
        '        <p>%s</p>\n      </div>' % q for q in C.UNKNOWNS)
    return ('<section class="sec sc-unknowns" id="unknowns">\n  <div class="wrap">\n'
            '    <h2 class="wide">What we do not know yet</h2>\n'
            '    <div class="sc-qgrid">\n%s\n    </div>\n  </div>\n</section>' % out)


def sources():
    rows = []
    for s in C.SOURCES:
        rows.append(
            '        <li class="sc-src" id="sc-src-%d">\n'
            '          <span class="sc-src-n">%d</span>\n'
            '          <span class="sc-src-cite">%s</span>\n'
            '          <span class="sc-src-quote">%s</span>\n'
            '          <a class="sc-src-link" href="%s" target="_blank" rel="noopener">Open the source &#8599;</a>\n'
            '        </li>' % (s["n"], s["n"], s["apa"], s["shows"], s["url"]))
    return ('<section class="sec sc-sources-sec" id="sources">\n  <div class="wrap">\n'
            '    <details class="sc-sources">\n'
            '      <summary>Sources for this scenario</summary>\n'
            '      <ol class="sc-srclist">\n%s\n      </ol>\n'
            '    </details>\n  </div>\n</section>' % "\n".join(rows))


def head():
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            % (TITLE, DESC) + FONTS + '\n'
            '<link rel="stylesheet" href="assets/scenario.css">\n'
            '<noscript><style>'
            '.sc-panel[hidden],.sc-tabpanel[hidden]{display:block !important}'
            '.sc-panel-today,.sc-panel-jenja{display:block !important}'
            '.sc-slide-today,.sc-slide-jenja{opacity:1 !important;visibility:visible !important}'
            '.sc-slide{display:block !important}'
            '.sc-jenja-only{display:none}'
            '</style></noscript>\n'
            '</head>\n<body>\n')


def main():
    body = "\n".join([hero(), numbers(), island(), cards(), pathway_tabs(), unknowns(), sources()])
    tip = ('<script type="application/json" id="sc-sources-data">%s</script>\n'
           '<script src="assets/scenario.js" defer></script>'
           % json.dumps(source_map(), ensure_ascii=False))
    html = fix_footer_logo(head() + nav(NAV_ACTIVE) + "\n" + body + "\n" + tip + "\n" + FOOTER + "\n</body>\n</html>\n")
    out = os.path.join(SITE, PAGE)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("%s written (%d bytes)" % (PAGE, len(html)))


if __name__ == "__main__":
    main()
