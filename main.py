"""Inspired-by Libre kitchen perfumery entry.

Design: every public note is present and grouped top/heart/base
exactly as the brief lists them, lavender appearing in both top
and heart as it does in the reference structure. Amounts are
grams on a 0.01 g kitchen scale for one 20.00 g bottle at 18%
fragrance: 3.60 g of scent materials plus 16.40 g perfumer's
alcohol, and the arithmetic is auditable in the text itself
(top 1.55 + heart 1.25 + base 0.80 = 3.60; 3.60 + 16.40 =
20.00). Mandarin and petitgrain keep the opening bright rather
than soapy, blackcurrant is held to 0.20 g so it reads as a
tart accent instead of jam, orange blossom leads the heart
over jasmine, and the base stays a soft musk/vanilla/cedar bed
with only 0.10 g ambergris accord (ambroxan, the measurable
kitchen stand-in) for the mineral warmth. Steps are three
numbered moves a beginner can finish at a table: weigh into
alcohol, macerate dark 14 days with daily shakes the first
week, rest 48 hours. One patch-test note closes it. It is
labelled an original inspired-by blend, never the proprietary
formula.
"""

import os

TEXT = """Libre-inspired, original blend — one 20.00g bottle, 18% fragrance. Weigh on a 0.01g scale.
Top: mandarin 0.65g, lavender 0.45g, petitgrain 0.25g, blackcurrant 0.20g.
Heart: orange blossom 0.55g, lavender 0.35g, jasmine 0.35g.
Base: musk 0.35g, vanilla 0.20g, cedar 0.15g, ambergris accord 0.10g.
Scent total 3.60g + perfumer's alcohol 16.40g = 20.00g.
1) Weigh alcohol into a glass bottle first, tare between additions so the 0.10g stays honest, then add base, heart, top; swirl 1 minute. 2) Macerate dark and cool 14 days, shaking daily the first week. 3) Rest 48 hours, then decant; lavender-orange blossom leads, musk-vanilla stays.
Patch test: one spray inside the elbow, wait 24 hours; skip if it itches or reddens. Keep off broken skin; flammable until dry."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(TEXT)
