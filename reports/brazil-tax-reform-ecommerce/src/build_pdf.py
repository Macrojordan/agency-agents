"""Build the report PDF from markdown sections via HTML + WeasyPrint."""
import os
import markdown
from weasyprint import HTML

BASE = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.dirname(__file__)
SECTIONS = [
    "01_cover_exec.md",
    "02_reform_marketplaces.md",
    "03_sellers_platforms_software.md",
    "035_industria.md",
    "04_hypotheses_framework_risks.md",
]

md_text = "\n\n".join(open(os.path.join(SRC, s), encoding="utf-8").read() for s in SECTIONS)

body = markdown.markdown(md_text, extensions=["tables", "attr_list", "md_in_html", "smarty"])

CSS = """
@page {
  size: A4;
  margin: 18mm 15mm 17mm 15mm;
  @top-left { content: "Primer da Reforma Tributária: O Grande Replatforming do E-commerce Brasileiro"; font-size: 7pt; color: #9E1B32; font-family: Helvetica, Arial, sans-serif; }
  @top-right { content: "Junho 2026"; font-size: 7pt; color: #888; font-family: Helvetica, Arial, sans-serif; }
  @bottom-right { content: counter(page); font-size: 8pt; color: #888; font-family: Helvetica, Arial, sans-serif; }
  @bottom-left { content: "Research temático independente — estimativas ilustrativas; não constitui recomendação de investimento"; font-size: 6.5pt; color: #AAAAAA; font-family: Helvetica, Arial, sans-serif; }
}
body { font-family: Helvetica, Arial, sans-serif; font-size: 9.2pt; line-height: 1.42; color: #1A1A1A; }
.masthead { border-bottom: 3px solid #9E1B32; padding-bottom: 4px; margin-bottom: 10px; }
.eyebrow { color: #9E1B32; font-weight: bold; font-size: 8.5pt; letter-spacing: 0.4px; margin: 0; text-transform: uppercase; }
.date { color: #666; font-size: 8.5pt; margin: 2px 0 0 0; }
h1 { color: #9E1B32; font-size: 17pt; line-height: 1.18; margin: 10px 0 4px 0; }
h1 + h2 { color: #444; font-size: 11.5pt; font-weight: normal; font-style: italic; margin-top: 0; border: none; }
h2 { color: #1F3864; font-size: 12.5pt; margin: 14px 0 5px 0; border-bottom: 1px solid #D9D9D9; padding-bottom: 2px; }
h3 { color: #9E1B32; font-size: 10.5pt; margin: 11px 0 4px 0; }
p { margin: 5px 0; text-align: justify; }
li { margin: 2.5px 0; text-align: justify; }
strong { color: #111; }
img { max-width: 100%; max-height: 88mm; margin: 7px auto 1px auto; display: block; }
img + em, p > em:only-child { font-size: 7.4pt; color: #777; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 7.9pt; }
th { background: #9E1B32; color: white; padding: 4px 6px; text-align: left; font-size: 7.9pt; }
td { border-bottom: 1px solid #E2E2E2; padding: 4px 6px; vertical-align: top; }
tr:nth-child(even) td { background: #F7F4F4; }
blockquote { border-left: 3px solid #C99700; background: #FBF7EC; margin: 8px 0; padding: 5px 10px; font-size: 8.3pt; color: #555; }
.sidebar { border: 1.4px solid #9E1B32; background: #FBF1F3; padding: 8px 12px; margin: 10px 0; font-size: 8.6pt; }
.sidebar p { margin: 2px 0; color: #9E1B32; font-size: 9.5pt; }
.sidebar ul { margin: 4px 0 2px 16px; padding: 0; }
.sidebar li { margin: 3px 0; }
.pagebreak { page-break-after: always; }
"""

html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
out_html = os.path.join(BASE, "report.html")
open(out_html, "w", encoding="utf-8").write(html)
HTML(out_html, base_url=BASE).write_pdf(os.path.join(BASE, "Primer_Reforma_Tributaria_Ecommerce_BR.pdf"))
print("PDF written")
