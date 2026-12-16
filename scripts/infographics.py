# -*- coding: utf-8 -*-
"""Code-drawn infographics (HTML + CSS in assets/pages.css, .ig-*), responsive
so the text stays readable on a phone. Used by blog posts and solution pages."""
import html


def flow(title, steps, note=""):
    """steps: [(label, detail)] drawn as a numbered left-to-right pipeline."""
    items = "".join(
        '<li class="ig-step"><span class="ig-n">%d</span><strong>%s</strong><span>%s</span></li>' % (i + 1, l, d)
        for i, (l, d) in enumerate(steps))
    n = '<p class="ig-note">%s</p>' % note if note else ""
    return '<div class="ig ig-flow-wrap"><div class="ig-title">%s</div><ol class="ig-flow">%s</ol>%s</div>' % (title, items, n)


def progress(title, rows, note=""):
    """rows: [(scheme, now_pct, slab_pct, now_label, gap_label, tone)] tone in indigo|teal|amber."""
    out = []
    for name, now, slab, now_l, gap_l, tone in rows:
        out.append(
            '<div class="ig-prow"><div class="ig-plabel"><strong>%s</strong><span>%s</span></div>'
            '<div class="ig-bar"><div class="ig-fill %s" style="width:%d%%"></div>'
            '<div class="ig-slab" style="left:%d%%"><span>slab</span></div></div>'
            '<div class="ig-gap">%s</div></div>' % (name, now_l, tone, min(now, 100), min(slab, 100), gap_l))
    n = '<p class="ig-note">%s</p>' % note if note else ""
    return '<div class="ig"><div class="ig-title">%s</div>%s%s</div>' % (title, "".join(out), n)


def compare(title, left_h, right_h, rows):
    """rows: [(before, after)] side by side."""
    body = "".join('<div class="ig-cmp-row"><div class="ig-before">%s</div><div class="ig-arrow">to</div><div class="ig-after">%s</div></div>' % (a, b)
                   for a, b in rows)
    return ('<div class="ig"><div class="ig-title">%s</div><div class="ig-cmp-head"><span>%s</span><span></span><span>%s</span></div>%s</div>'
            % (title, left_h, right_h, body))


def tiles(title, items):
    """items: [(big, small, tone)]"""
    t = "".join('<div class="ig-tile %s"><strong>%s</strong><span>%s</span></div>' % (tone, b, s) for b, s, tone in items)
    return '<div class="ig"><div class="ig-title">%s</div><div class="ig-tiles">%s</div></div>' % (title, t)


def gates(title, gate_rows, comp_rows, result):
    """Sales plan: gates (open/closed) feeding components, then the statement line."""
    g = "".join('<div class="ig-gate %s"><strong>%s</strong><span>%s</span></div>' % ("open" if ok else "closed", n, d)
                for n, d, ok in gate_rows)
    c = "".join('<div class="ig-comp"><strong>%s</strong><span>%s</span></div>' % (n, d) for n, d in comp_rows)
    return ('<div class="ig"><div class="ig-title">%s</div><div class="ig-gates-wrap">'
            '<div><div class="ig-sub">Gates decide whether the plan pays</div><div class="ig-gates">%s</div></div>'
            '<div><div class="ig-sub">Components decide how much</div><div class="ig-comps">%s</div></div></div>'
            '<div class="ig-result">%s</div></div>' % (title, g, c, result))
