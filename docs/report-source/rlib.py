"""Shared report toolkit: fonts, styles, page chrome, tables, charts."""
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, StyleSheet1
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Paragraph, Spacer, Table, TableStyle, Image,
                                KeepTogether, PageBreak, Flowable)

FONT_DIR = "/usr/share/fonts/truetype/liberation"

INK = colors.HexColor("#14161A")
BODY = colors.HexColor("#22262C")
MUTED = colors.HexColor("#5C6470")
HAIR = colors.HexColor("#DFE3E9")
ACCENT = colors.HexColor("#1F4FD8")
SOFT = colors.HexColor("#EEF2FF")
GREEN = colors.HexColor("#0F7A5A")
AMBER = colors.HexColor("#A35A12")
RED = colors.HexColor("#B3261E")
PAPER = colors.HexColor("#FFFFFF")
ZEBRA = colors.HexColor("#F7F8FA")

PAGE_W, PAGE_H = A4
MARGIN_L = MARGIN_R = 20 * mm
MARGIN_T = 24 * mm
MARGIN_B = 20 * mm
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

COURSE_LINE = "CSE341 Software Testing, Validation and Verification"
REPO = "github.com/Yahia-F21/-Banking-System"


def register_fonts():
    pdfmetrics.registerFont(TTFont("LibSans", f"{FONT_DIR}/LiberationSans-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("LibSans-B", f"{FONT_DIR}/LiberationSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("LibSans-I", f"{FONT_DIR}/LiberationSans-Italic.ttf"))
    pdfmetrics.registerFont(TTFont("LibSans-BI", f"{FONT_DIR}/LiberationSans-BoldItalic.ttf"))
    pdfmetrics.registerFont(TTFont("LibSerif", f"{FONT_DIR}/LiberationSerif-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("LibSerif-B", f"{FONT_DIR}/LiberationSerif-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("LibSerif-I", f"{FONT_DIR}/LiberationSerif-Italic.ttf"))
    pdfmetrics.registerFont(TTFont("LibMono", f"{FONT_DIR}/LiberationMono-Regular.ttf"))
    pdfmetrics.registerFontFamily("LibSans", normal="LibSans", bold="LibSans-B",
                                  italic="LibSans-I", boldItalic="LibSans-BI")
    pdfmetrics.registerFontFamily("LibSerif", normal="LibSerif", bold="LibSerif-B",
                                  italic="LibSerif-I", boldItalic="LibSerif-B")


def styles():
    ss = StyleSheet1()
    ss.add(ParagraphStyle("body", fontName="LibSans", fontSize=9.5, leading=14.2,
                          textColor=BODY, alignment=TA_JUSTIFY, spaceAfter=7,
                          allowWidows=1, allowOrphans=1, splitLongWords=1))
    ss.add(ParagraphStyle("bodyL", parent=ss["body"], alignment=TA_LEFT))
    ss.add(ParagraphStyle("lead", parent=ss["body"], fontSize=10.6, leading=16,
                          textColor=INK, spaceAfter=9))
    ss.add(ParagraphStyle("h1", fontName="LibSans-B", fontSize=17, leading=21,
                          textColor=INK, spaceBefore=2, spaceAfter=3))
    ss.add(ParagraphStyle("h2", fontName="LibSans-B", fontSize=11.4, leading=15,
                          textColor=INK, spaceBefore=13, spaceAfter=4))
    ss.add(ParagraphStyle("h3", fontName="LibSans-B", fontSize=9.6, leading=13,
                          textColor=ACCENT, spaceBefore=9, spaceAfter=3))
    ss.add(ParagraphStyle("eyebrow", fontName="LibSans-B", fontSize=7.4, leading=10,
                          textColor=ACCENT, spaceAfter=2))
    ss.add(ParagraphStyle("caption", fontName="LibSans", fontSize=7.8, leading=10.6,
                          textColor=MUTED, spaceBefore=3, spaceAfter=9))
    ss.add(ParagraphStyle("tablecap", fontName="LibSans-B", fontSize=7.8, leading=10.6,
                          textColor=MUTED, spaceBefore=2, spaceAfter=3))
    ss.add(ParagraphStyle("cell", fontName="LibSans", fontSize=7.9, leading=10.3,
                          textColor=BODY, alignment=TA_LEFT))
    ss.add(ParagraphStyle("cellB", parent=ss["cell"], fontName="LibSans-B", textColor=INK))
    ss.add(ParagraphStyle("cellHead", fontName="LibSans-B", fontSize=7.5, leading=9.6,
                          textColor=MUTED))
    ss.add(ParagraphStyle("mono", fontName="LibMono", fontSize=7.6, leading=10.4,
                          textColor=BODY, spaceAfter=6))
    ss.add(ParagraphStyle("quote", parent=ss["body"], fontName="LibSerif-I", fontSize=9.8,
                          leading=14.6, textColor=MUTED, leftIndent=10, spaceBefore=2,
                          spaceAfter=8))
    ss.add(ParagraphStyle("tocH", fontName="LibSans-B", fontSize=15, textColor=INK,
                          spaceAfter=8))
    ss.add(ParagraphStyle("toc1", fontName="LibSans-B", fontSize=9.2, leading=17,
                          textColor=INK))
    ss.add(ParagraphStyle("toc2", fontName="LibSans", fontSize=8.6, leading=13.4,
                          textColor=BODY, leftIndent=14))
    ss.add(ParagraphStyle("bullet", parent=ss["body"], leftIndent=12, bulletIndent=2,
                          spaceAfter=4))
    return ss


class Rule(Flowable):
    """Horizontal hairline."""
    def __init__(self, width=CONTENT_W, thickness=0.6, color=HAIR, space_before=2, space_after=6):
        Flowable.__init__(self)
        self.width_ = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after

    def wrap(self, aw, ah):
        return (self.width_, self.thickness + self.sb + self.sa)

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, self.sa, self.width_, self.sa)


class SectionMark(Flowable):
    """Numbered section heading drawn as a rule + number + title, registered with the TOC."""
    def __init__(self, number, title, toc_level=0):
        Flowable.__init__(self)
        self.number = number
        self.title = title
        self._toc_level = toc_level
        self._toc_text = f"{number}   {title}" if number else title

    def wrap(self, aw, ah):
        self.width_ = aw
        self.height_ = 30
        return (aw, self.height_)

    def draw(self):
        c = self.canv
        c.setFillColor(ACCENT)
        c.rect(0, self.height_ - 3, 26, 3, stroke=0, fill=1)
        c.setFillColor(ACCENT)
        c.setFont("LibSans-B", 9)
        c.drawString(0, 8, self.number.upper())
        c.setFillColor(INK)
        c.setFont("LibSans-B", 15)
        c.drawString(26, 6, self.title)


def h1(number, title):
    return SectionMark(number, title, 0)


def h2(text):
    p = Paragraph(text, styles()["h2"])
    p._toc_level = 1
    p._toc_text = text
    return p


def P(text, style="body"):
    return Paragraph(text, styles()[style])


def bullets(items, style="bullet"):
    out = []
    for it in items:
        out.append(Paragraph(it, styles()[style], bulletText="\u2022"))
    return out


def make_table(rows, widths, header=True, fontsize=7.9, zebra=True,
               col_align=None, head_bg=SOFT, caption=None, repeat=1,
               pad=3.6, first_col_bold=False):
    """rows: list of lists of str or flowables."""
    st = styles()
    data = []
    for r_i, row in enumerate(rows):
        cells = []
        for c_i, cell in enumerate(row):
            if isinstance(cell, Flowable):
                cells.append(cell)
                continue
            style = st["cellHead"] if (header and r_i == 0) else st["cell"]
            if first_col_bold and c_i == 0 and not (header and r_i == 0):
                style = st["cellB"]
            cells.append(Paragraph(str(cell), style))
        data.append(cells)

    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad - 0.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HAIR),
    ]
    if header:
        cmds += [
            ("BACKGROUND", (0, 0), (-1, 0), head_bg),
            ("LINEBELOW", (0, 0), (-1, 0), 0.7, colors.HexColor("#C9D2E4")),
        ]
    if zebra:
        for i in range(1 if header else 0, len(data)):
            if (i % 2 == 0):
                cmds.append(("BACKGROUND", (0, i), (-1, i), ZEBRA))
    if col_align:
        for i, a in enumerate(col_align):
            cmds.append(("ALIGN", (i, 0), (i, -1), a))
    t = Table(data, colWidths=widths, repeatRows=repeat if header else 0, hAlign="LEFT")
    t.setStyle(TableStyle(cmds))
    if caption:
        return [t, Paragraph(caption, st["tablecap"])]
    return t


def kv_block(pairs, widths=(120, CONTENT_W - 120)):
    rows = [[k, v] for k, v in pairs]
    t = Table([[Paragraph(k, styles()["cellB"]), Paragraph(v, styles()["cell"])] for k, v in rows],
              colWidths=list(widths), hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HAIR),
        ("TOPPADDING", (0, 0), (-1, -1), 3.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.6),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def figure(path, width, caption, max_h=None):
    from PIL import Image as PILImage
    iw, ih = PILImage.open(path).size
    h = width * ih / iw
    if max_h and h > max_h:
        h = max_h
        width = h * iw / ih
    img = Image(path, width=width, height=h)
    img.hAlign = "LEFT"
    return KeepTogether([img, Paragraph(caption, styles()["caption"])])


# ---------------------------------------------------------------- charts
def make_charts(outdir, jacoco_csv, log_path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
    import csv as _csv
    import re

    os.makedirs(outdir, exist_ok=True)
    plt.rcParams.update({
        "font.family": "Liberation Sans",
        "font.size": 8.5,
        "axes.edgecolor": "#DFE3E9",
        "axes.labelcolor": "#22262C",
        "text.color": "#22262C",
        "xtick.color": "#5C6470",
        "ytick.color": "#5C6470",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # ---- tests per suite (verified from test-run.log, 29 Dec 2026)
    counts = {"WhiteBoxTest": 40, "BlackBoxTest": 39, "UiTest": 24, "StateBasedTest": 18,
              "AccountTest": 11, "MutationExecutionTest": 10, "CreditScoreServiceTest": 8,
              "BankingIntegrationTest": 6, "TopDownBottomUpTest": 4}
    order = ["WhiteBoxTest", "BlackBoxTest", "UiTest", "StateBasedTest", "AccountTest",
             "MutationExecutionTest", "CreditScoreServiceTest", "BankingIntegrationTest",
             "TopDownBottomUpTest"]
    labels = [n for n in order if n in counts]
    vals = [counts[n] for n in labels]
    fig, ax = plt.subplots(figsize=(5.4, 2.5), dpi=220)
    ypos = range(len(labels))
    ax.barh(list(ypos), vals, color="#1F4FD8", height=0.62)
    ax.set_yticks(list(ypos))
    ax.set_yticklabels(labels, fontsize=7.8)
    ax.invert_yaxis()
    for i, v in enumerate(vals):
        ax.text(v + 0.7, i, str(v), va="center", fontsize=7.8, color="#22262C")
    ax.set_xlim(0, max(vals) * 1.16)
    ax.set_xlabel("tests", fontsize=7.6)
    ax.grid(axis="x", color="#EEF0F4", linewidth=0.7)
    ax.set_axisbelow(True)
    for s in ("left",):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="both", length=0)
    fig.tight_layout(pad=0.4)
    fig.savefig(f"{outdir}/tests_by_suite.png", transparent=False, facecolor="white")
    plt.close(fig)

    # ---- coverage per class
    rows = []
    with open(jacoco_csv, newline="", encoding="utf-8") as fh:
        for r in _csv.DictReader(fh):
            rows.append(r)
    rows.sort(key=lambda r: r["CLASS"])
    names = [r["CLASS"] for r in rows]
    br = [100 * int(r["BRANCH_COVERED"]) / max(1, int(r["BRANCH_COVERED"]) + int(r["BRANCH_MISSED"])) for r in rows]
    ln = [100 * int(r["LINE_COVERED"]) / max(1, int(r["LINE_COVERED"]) + int(r["LINE_MISSED"])) for r in rows]
    fig, ax = plt.subplots(figsize=(5.6, 2.4), dpi=220)
    x = range(len(names))
    w = 0.36
    ax.bar([i - w / 2 for i in x], br, width=w, color="#1F4FD8", label="branches")
    ax.bar([i + w / 2 for i in x], ln, width=w, color="#8FA8EC", label="lines")
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=7.4, rotation=12, ha="right")
    ax.set_ylim(60, 104)
    ax.set_ylabel("% covered", fontsize=7.6)
    ax.legend(frameon=False, fontsize=7.2, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
    ax.grid(axis="y", color="#EEF0F4", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=0)
    for i, (b, l) in enumerate(zip(br, ln)):
        if b < 99.5 or l < 99.5:
            ax.text(i, min(b, l) - 3.4, f"{min(b, l):.0f}%", ha="center", fontsize=6.8, color="#A35A12")
    fig.tight_layout(pad=0.4)
    fig.savefig(f"{outdir}/coverage_by_class.png", facecolor="white")
    plt.close(fig)

    # ---- state machine
    fig, ax = plt.subplots(figsize=(5.7, 2.5), dpi=220)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.6)
    ax.axis("off")
    nodes = {
        "Unverified": (1.5, 3.3),
        "Verified": (5.0, 3.3),
        "Suspended": (8.5, 3.3),
        "Closed": (5.0, 0.95),
    }
    for name, (x, y) in nodes.items():
        ax.add_patch(FancyBboxPatch((x - 1.15, y - 0.42), 2.3, 0.84,
                                    boxstyle="round,pad=0.02,rounding_size=0.18",
                                    linewidth=1.0, edgecolor="#1F4FD8",
                                    facecolor="#EEF2FF"))
        ax.text(x, y, name, ha="center", va="center", fontsize=8.4, color="#14161A",
                fontweight="bold")

    def arrow(a, b, label, rad=0.0, dx=0.0, dy=0.0, ha="center", va="center"):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        ap = FancyArrowPatch((x1, y1), (x2, y2), connectionstyle=f"arc3,rad={rad}",
                             arrowstyle="-|>", mutation_scale=9, linewidth=0.9,
                             color="#5C6470", shrinkA=26, shrinkB=26)
        ax.add_patch(ap)
        ax.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, label, fontsize=6.9,
                color="#5C6470", ha=ha, va=va)

    arrow("Unverified", "Verified", "Verify", dy=0.28)
    arrow("Verified", "Suspended", "Violation", dy=0.28)
    arrow("Suspended", "Verified", "Appeal", dy=-0.30)
    arrow("Unverified", "Closed", "AdminAction", rad=-0.18, dx=-0.62, dy=0.15, ha="right")
    arrow("Verified", "Closed", "AdminAction", rad=0.0, dx=0.62, dy=0.0, ha="left")
    arrow("Suspended", "Closed", "AdminAction", rad=0.18, dx=0.62, dy=0.15, ha="left")
    fig.tight_layout(pad=0.2)
    fig.savefig(f"{outdir}/state_machine.png", facecolor="white")
    plt.close(fig)
    return counts
