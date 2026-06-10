"""Generate all figures for the Brazil Tax Reform x Marketplaces thematic report."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "figures")
os.makedirs(OUT, exist_ok=True)

RED = "#9E1B32"
NAVY = "#1F3864"
GOLD = "#C99700"
GRAY = "#8C8C8C"
LGRAY = "#D9D9D9"
GREEN = "#3A7D44"
ORANGE = "#D2691E"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.edgecolor": "#BBBBBB",
    "axes.linewidth": 0.8,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.grid": True,
    "grid.color": "#E8E8E8",
    "grid.linewidth": 0.6,
    "legend.frameon": False,
})

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=160, bbox_inches="tight")
    plt.close(fig)
    print("saved", name)

def despine(ax, all_=False):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    if all_:
        for s in ["left", "bottom"]:
            ax.spines[s].set_visible(False)

# ---------------------------------------------------------------- fig01 complexity
fig, ax = plt.subplots(figsize=(6.2, 3.0))
labels = ["Brazil", "LatAm avg.", "World avg.", "OECD avg.", "Estonia\n(best in class)"]
vals = [1501, 317, 234, 158, 50]
colors = [RED, GRAY, GRAY, NAVY, LGRAY]
bars = ax.bar(labels, vals, color=colors, width=0.62)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 28, f"{v:,}", ha="center", fontweight="bold", fontsize=9)
ax.set_ylabel("Hours per year")
ax.set_title("Hours per Year Spent Complying with Tax Obligations (mid-size firm)")
ax.set_ylim(0, 1700)
despine(ax)
save(fig, "fig01_compliance_hours.png")

# ---------------------------------------------------------------- fig02 timeline gantt
fig, ax = plt.subplots(figsize=(8.6, 3.6))
rows = [
    ("PIS/Cofins (federal)", 2018, 2027, GRAY),
    ("IPI (federal)", 2018, 2027, GRAY),
    ("ICMS (states)", 2018, 2033, GRAY),
    ("ISS (municipalities)", 2018, 2033, GRAY),
    ("CBS @ 0.9% test", 2026, 2027, GOLD),
    ("CBS full rate (~9.3%)", 2027, 2036, NAVY),
    ("IBS @ 0.1% test", 2026, 2029, GOLD),
    ("IBS ramp 10%→90% of ICMS/ISS", 2029, 2033, ORANGE),
    ("IBS full rate (~18.7%)", 2033, 2036, RED),
    ("Selective Tax (IS)", 2027, 2036, "#6A5ACD"),
    ("Split payment (opt-in→mandatory)", 2027, 2036, GREEN),
]
ax.set_xlim(2025.4, 2036)
for i, (label, x0, x1, c) in enumerate(rows[::-1]):
    fade = dict(alpha=0.45) if c == GRAY else {}
    ax.barh(i, x1 - x0, left=x0, height=0.62, color=c, **fade)
    ax.text(x0 - 0.12, i, label, ha="right", va="center", fontsize=8)
ax.axvline(2026.45, color=RED, lw=1.2, ls="--")
ax.text(2026.5, len(rows) - 0.2, "WE ARE\nHERE", color=RED, fontsize=8, fontweight="bold")
ax.set_yticks([])
ax.set_xticks(range(2026, 2037))
ax.set_xticklabels([str(y) for y in range(2026, 2037)], fontsize=8)
ax.set_title("The 2026-2033 Transition: Old Taxes Phase Out as Dual VAT Phases In")
ax.grid(axis="y", visible=False)
despine(ax, all_=True)
fig.subplots_adjust(left=0.30)
save(fig, "fig02_transition_timeline.png")

# ---------------------------------------------------------------- fig03 VAT rates
fig, ax = plt.subplots(figsize=(6.4, 3.2))
pairs = [("Brazil (2033E)", 28.0), ("Hungary", 27.0), ("Finland", 25.5), ("Denmark", 25.0),
         ("Sweden", 25.0), ("Portugal", 23.0), ("Argentina", 21.0), ("Chile", 19.0),
         ("Colombia", 19.0), ("OECD avg.", 19.2), ("Mexico", 16.0)]
labels = [p[0] for p in pairs][::-1]
vals = [p[1] for p in pairs][::-1]
colors = [RED if "Brazil" in l else (NAVY if "OECD" in l else LGRAY) for l in labels]
bars = ax.barh(labels, vals, color=colors, height=0.62)
for b, v in zip(bars, vals):
    ax.text(v + 0.3, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8,
            fontweight="bold" if v == 28.0 else "normal")
ax.set_xlim(0, 31)
ax.set_title("Standard VAT Rates: Brazil Set to Top the Global League Table")
ax.grid(axis="y", visible=False)
despine(ax)
save(fig, "fig03_vat_rates_world.png")

# ---------------------------------------------------------------- fig04 taxes replaced donut
fig, ax = plt.subplots(figsize=(5.4, 3.4))
parts = [("ICMS (27 state laws)", 780, RED), ("PIS/Cofins", 520, NAVY),
         ("ISS (5,570 municipal laws)", 125, GOLD), ("IPI", 75, GRAY)]
vals = [p[1] for p in parts]
ax.pie(vals, labels=[f"{p[0]}\nR${p[1]}bn" for p in parts], colors=[p[2] for p in parts],
       wedgeprops=dict(width=0.42, edgecolor="white"), autopct="%1.0f%%",
       pctdistance=0.79, textprops=dict(fontsize=8))
ax.text(0, 0, "~R$1.5tn\n(~13% of GDP)\nmigrates to\nCBS + IBS", ha="center", va="center",
        fontsize=9, fontweight="bold", color=NAVY)
ax.set_title("Consumption Tax Revenue Being Replaced (2024A, R$ bn)")
save(fig, "fig04_taxes_replaced.png")

# ---------------------------------------------------------------- fig05 GMV history
fig, ax = plt.subplots(figsize=(6.6, 3.2))
years = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
gmv = [90, 145, 182, 215, 261, 330, 380, 428, 470, 516]
colors = [NAVY] * 7 + [LGRAY] * 3
bars = ax.bar([str(y) + ("E" if y > 2025 else "") for y in years], gmv, color=colors, width=0.66)
for b, v in zip(bars, gmv):
    ax.text(b.get_x() + b.get_width() / 2, v + 8, str(v), ha="center", fontsize=8)
ax.set_ylabel("R$ bn")
ax.set_title("Brazil E-commerce GMV (R$ bn): a R$380bn Market Meets a New Tax System")
ax.set_ylim(0, 580)
despine(ax)
save(fig, "fig05_ecommerce_gmv.png")

# ---------------------------------------------------------------- fig06 market share
fig, ax = plt.subplots(figsize=(6.4, 3.3))
players = ["Mercado\nLibre", "Shopee", "Amazon", "Magalu", "Shein", "Casas\nBahia", "TikTok\nShop", "Americanas", "Others\n(long tail)"]
share = [36, 14, 10, 9, 5, 4, 1, 2, 19]
colors = [GOLD, ORANGE, NAVY, "#0086D6", "#444444", RED, "#25F4EE", RED, LGRAY]
bars = ax.bar(players, share, color=colors, width=0.62)
for b, v in zip(bars, share):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.5, f"{v}%", ha="center", fontsize=8, fontweight="bold")
ax.set_ylabel("% of GMV")
ax.set_title("Brazil E-commerce GMV Share, 2025E (incl. cross-border platforms)")
ax.set_ylim(0, 42)
despine(ax)
save(fig, "fig06_market_share.png")

# ---------------------------------------------------------------- fig07 seller mix
fig, ax = plt.subplots(figsize=(6.4, 3.2))
cats = ["MEI", "Simples\nNacional", "Lucro\nPresumido", "Lucro\nReal", "Unregistered\n(CPF/informal)"]
sellers = [24, 56, 11, 4, 5]
gmv3p = [4, 31, 22, 41, 2]
x = np.arange(len(cats)); w = 0.36
b1 = ax.bar(x - w / 2, sellers, w, color=NAVY, label="% of active 3P sellers")
b2 = ax.bar(x + w / 2, gmv3p, w, color=RED, label="% of 3P GMV")
for bs in (b1, b2):
    for b in bs:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.0f}%", ha="center", fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=8)
ax.legend(loc="upper right", fontsize=8)
ax.set_title("Marketplace Seller Base by Tax Regime (our estimates)")
ax.set_ylim(0, 64)
despine(ax)
save(fig, "fig07_seller_mix.png")

# ---------------------------------------------------------------- fig08 old vs new diagram
fig, ax = plt.subplots(figsize=(8.4, 3.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
old = [("ICMS", "states, 27 laws,\nST + DIFAL + fiscal war"),
       ("ISS", "5,570 municipal\nlaws on services"),
       ("PIS", "federal,\ncumulative/non-cum."),
       ("Cofins", "federal,\nlitigation magnet"),
       ("IPI", "federal,\nmanufacturing")]
for i, (name, desc) in enumerate(old):
    y = 8.6 - i * 1.85
    ax.add_patch(FancyBboxPatch((0.2, y - 0.8), 2.6, 1.7, boxstyle="round,pad=0.06",
                                fc="#F2E3E6", ec=RED, lw=1))
    ax.text(1.5, y + 0.5, name, ha="center", fontweight="bold", fontsize=10, color=RED)
    ax.text(1.5, y - 0.35, desc, ha="center", fontsize=6.6, color="#555555")
ax.add_patch(FancyArrowPatch((3.1, 5), (4.6, 5), arrowstyle="-|>", mutation_scale=26, color=NAVY, lw=2.4))
ax.text(3.85, 5.45, "2026-33", ha="center", fontsize=8, color=NAVY, fontweight="bold")
new = [("CBS ≈ 9.3%", "federal VAT\n(replaces PIS/Cofins/IPI)", NAVY),
       ("IBS ≈ 18.7%", "state+municipal VAT\n(replaces ICMS/ISS)", RED),
       ("IS", "Selective Tax on harmful\ngoods (excise)", GRAY)]
for i, (name, desc, c) in enumerate(new):
    y = 7.6 - i * 2.6
    ax.add_patch(FancyBboxPatch((4.8, y - 1.0), 3.0, 2.1, boxstyle="round,pad=0.06",
                                fc="white", ec=c, lw=1.6))
    ax.text(6.3, y + 0.6, name, ha="center", fontweight="bold", fontsize=11, color=c)
    ax.text(6.3, y - 0.45, desc, ha="center", fontsize=7.2, color="#555555")
feats = ["Full, immediate input credits", "Destination principle (ends fiscal war)",
         "Tax 'por fora' on every invoice", "Split payment at settlement",
         "Uniform national rules & returns", "Cashback for low-income households"]
ax.text(9.05, 9.3, "Design features", ha="center", fontweight="bold", fontsize=9, color=NAVY)
for i, f in enumerate(feats):
    ax.text(8.15, 8.55 - i * 0.95, "✓ " + f, fontsize=7.6, color="#333333")
ax.set_title("From Five Overlapping Taxes to a Dual VAT + Excise", fontsize=11, fontweight="bold")
save(fig, "fig08_old_vs_new.png")

# ---------------------------------------------------------------- fig09 split payment flow
fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.6))
for ax in axes:
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ax = axes[0]
ax.set_title("TODAY: Seller Holds the Tax Float", fontsize=9.5, fontweight="bold", color=GRAY)
boxes = [("Buyer pays\nR$128", 0.3, 7.6, GRAY), ("Platform/acquirer\nsettles D+2-30", 3.6, 7.6, GRAY),
         ("Seller receives\nR$128 less fees", 6.9, 7.6, NAVY),
         ("Seller pays taxes\nday ~25 of M+1", 6.9, 3.2, RED)]
for txt, x, y, c in boxes:
    ax.add_patch(FancyBboxPatch((x, y - 0.9), 2.8, 1.8, boxstyle="round,pad=0.06", fc="white", ec=c, lw=1.4))
    ax.text(x + 1.4, y, txt, ha="center", va="center", fontsize=7.4)
ax.add_patch(FancyArrowPatch((3.15, 7.6), (3.55, 7.6), arrowstyle="-|>", mutation_scale=15, color=GRAY))
ax.add_patch(FancyArrowPatch((6.45, 7.6), (6.85, 7.6), arrowstyle="-|>", mutation_scale=15, color=GRAY))
ax.add_patch(FancyArrowPatch((8.3, 6.6), (8.3, 4.2), arrowstyle="-|>", mutation_scale=15, color=RED))
ax.text(4.3, 5.0, "30-55 days of tax float\nfunds seller working\ncapital today", fontsize=7.4, color=RED, ha="center")
ax = axes[1]
ax.set_title("2027+: Split Payment Removes the Float", fontsize=9.5, fontweight="bold", color=NAVY)
boxes = [("Buyer pays\nR$128", 0.3, 7.6, GRAY), ("Payment rail splits\nat settlement", 3.6, 7.6, NAVY),
         ("Seller receives\nR$100 net of tax", 6.9, 7.6, NAVY), ("Tax authority gets\nR$28 in real time", 6.9, 3.2, GREEN)]
for txt, x, y, c in boxes:
    ax.add_patch(FancyBboxPatch((x, y - 0.9), 2.8, 1.8, boxstyle="round,pad=0.06", fc="white", ec=c, lw=1.4))
    ax.text(x + 1.4, y, txt, ha="center", va="center", fontsize=7.4)
ax.add_patch(FancyArrowPatch((3.15, 7.6), (3.55, 7.6), arrowstyle="-|>", mutation_scale=15, color=GRAY))
ax.add_patch(FancyArrowPatch((6.45, 7.6), (6.85, 7.6), arrowstyle="-|>", mutation_scale=15, color=NAVY))
ax.add_patch(FancyArrowPatch((5.0, 6.6), (6.85, 3.6), arrowstyle="-|>", mutation_scale=15, color=GREEN))
ax.text(3.0, 4.4, "Pix & boleto first;\ncards in later phases", fontsize=7.4, color=GREEN, ha="center")
fig.suptitle("Split Payment: the End of the Tax Float in Brazilian E-commerce", fontsize=11, fontweight="bold", y=1.02)
save(fig, "fig09_split_payment.png")

# ---------------------------------------------------------------- fig10 liability tree
fig, ax = plt.subplots(figsize=(8.6, 4.0))
ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")
def node(x, y, w, h, text, c, fs=7.8, fc="white"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.06", fc=fc, ec=c, lw=1.4))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs)
def arrow(x0, y0, x1, y1, label="", c=GRAY):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=14, color=c, lw=1.2))
    if label:
        ax.text((x0 + x1) / 2 + 0.12, (y0 + y1) / 2 + 0.18, label, fontsize=7.2, color=c, fontweight="bold")
node(6, 9.0, 5.6, 1.3, "Sale intermediated by a digital platform\n(platform controls payment, terms or delivery — LC 214, art. 22)", NAVY, 8)
node(2.6, 6.4, 3.6, 1.1, "Supplier located abroad\n(cross-border sale)", GRAY)
node(9.4, 6.4, 3.8, 1.1, "Domestic supplier", GRAY)
arrow(4.6, 8.3, 3.1, 7.0); arrow(7.4, 8.3, 8.9, 7.0)
node(2.6, 3.6, 4.0, 1.5, "PLATFORM PAYS AS SUBSTITUTE\nliable for IBS/CBS of the operation\n(regardless of seller behavior)", RED, 7.6, "#FBEDEF")
arrow(2.6, 5.8, 2.6, 4.4)
node(7.6, 4.2, 3.2, 1.1, "Seller issues e-invoice and\nis a registered taxpayer?", NAVY)
arrow(9.4, 5.8, 8.2, 4.8)
node(5.9, 1.6, 3.4, 1.3, "Platform NOT liable;\nsplit payment settles the tax", GREEN, 7.6)
node(10.4, 1.6, 3.4, 1.3, "PLATFORM JOINTLY LIABLE\nfor unpaid IBS/CBS", RED, 7.6, "#FBEDEF")
arrow(6.9, 3.6, 6.3, 2.3, "YES", GREEN); arrow(8.6, 3.6, 9.8, 2.3, "NO", RED)
ax.set_title("Platform Liability Under LC 214/2025 (as adjusted by LC 227/2026)", fontsize=11, fontweight="bold")
save(fig, "fig10_liability_tree.png")

# ---------------------------------------------------------------- fig11 credit gap
fig, ax = plt.subplots(figsize=(6.4, 3.1))
cats = ["Regular regime\nseller", "Simples —\nhybrid option", "Simples —\ninside DAS", "MEI"]
vals = [28.0, 28.0, 8.0, 0.0]
colors = [NAVY, GREEN, ORANGE, RED]
bars = ax.bar(cats, vals, color=colors, width=0.58)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.6, f"R${v:.0f}", ha="center", fontweight="bold", fontsize=9)
ax.set_ylabel("Credit per R$100 sale (R$)")
ax.set_title("The B2B Credit Gap: IBS/CBS Credit a Business Buyer Receives per R$100 Purchase")
ax.set_ylim(0, 33)
despine(ax)
save(fig, "fig11_credit_gap.png")

# ---------------------------------------------------------------- fig12 seller archetype margins
fig, ax = plt.subplots(figsize=(7.0, 3.3))
archetypes = ["Electronics reseller\n(Lucro Real, ST today)", "Fashion brand\n(Simples, B2C)", "Home goods\n(Presumido, interstate)", "Beauty seller\n(Simples, was ST)", "Digital services\n(Presumido)"]
pre = [4.0, 12.0, 8.0, 10.0, 22.0]
post = [5.1, 11.6, 9.2, 11.8, 16.5]
x = np.arange(len(archetypes)); w = 0.36
b1 = ax.bar(x - w / 2, pre, w, color=GRAY, label="EBT margin today (%)")
b2 = ax.bar(x + w / 2, post, w, color=RED, label="EBT margin post-reform (%, 2033 steady state)")
for bs in (b1, b2):
    for b in bs:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.25, f"{b.get_height():.1f}", ha="center", fontsize=7.6)
ax.set_xticks(x); ax.set_xticklabels(archetypes, fontsize=7.2)
ax.legend(fontsize=8)
ax.set_title("Illustrative Seller Margin Walk by Archetype (our estimates)")
despine(ax)
save(fig, "fig12_seller_archetypes.png")

# ---------------------------------------------------------------- fig13 working capital
fig, ax = plt.subplots(figsize=(6.4, 3.1))
cats = ["Seller on monthly\ntax settlement (today)", "Split payment\n(2027+)"]
float_days = [38, 0]
bars = ax.bar(cats, float_days, color=[NAVY, RED], width=0.45)
for b, v in zip(bars, float_days):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.8, f"{v} days", ha="center", fontweight="bold")
ax.set_ylabel("Avg. days of tax float")
ax2 = ax.twinx()
ax2.set_ylabel("Working capital release/(need), % of annualized sales", fontsize=7.5, color=RED)
ax2.set_ylim(0, 4.4)
ax2.plot([0, 1], [2.9, 0], color=RED, marker="o", lw=1.5)
ax2.text(0.5, 1.7, "≈ 2.9% of sales in extra\nworking capital need", color=RED, fontsize=8, ha="center")
ax2.grid(visible=False)
ax.set_title("Split Payment Working Capital Shock for the Average Seller")
ax.set_ylim(0, 44)
despine(ax)
save(fig, "fig13_working_capital.png")

# ---------------------------------------------------------------- fig14 take-rate wedge
fig, ax = plt.subplots(figsize=(6.8, 3.3))
labels = ["Commission\ntoday (16.0%)", "Embedded\nISS+PIS/Cofins\ntoday", "Commission\nex-tax", "+ IBS/CBS\n@28% on fee", "Cost to seller\nwho can credit\n(regular/hybrid)", "Cost to Simples\nseller (no credit)"]
ax.bar(0, 16.0, color=GRAY, width=0.6)
ax.bar(1, 16.0 * 0.1165, color=LGRAY, width=0.6)
ax.bar(2, 14.14, color=NAVY, width=0.6)
ax.bar(3, 14.14 * 0.28, bottom=14.14, color=GOLD, width=0.6)
ax.bar(4, 14.14, color=GREEN, width=0.6)
ax.bar(5, 18.1, color=RED, width=0.6)
vals = [16.0, 1.9, 14.1, 18.1, 14.1, 18.1]
for i, v in enumerate(vals):
    yy = v + 0.35 if i != 3 else 18.1 + 0.35
    ax.text(i, yy, f"{v:.1f}%", ha="center", fontweight="bold", fontsize=8.5)
ax.set_xticks(range(6)); ax.set_xticklabels(labels, fontsize=7.0)
ax.set_ylabel("% of GMV")
ax.set_title("The Take-Rate Wedge: Same 16% Headline Commission, Two Very Different Costs")
ax.set_ylim(0, 22)
despine(ax)
save(fig, "fig14_take_rate_wedge.png")

# ---------------------------------------------------------------- fig15 price impact by category
fig, ax = plt.subplots(figsize=(6.8, 3.3))
cats = ["Electronics\n(regular sellers)", "Appliances", "Fashion\n(Simples-heavy)", "Beauty\n(ex-ST)", "Books\n(lose immunity)", "Digital goods\n& services", "Marketplace\nservices/ads", "Cross-border\nparcels"]
vals = [-1.5, -1.0, 1.5, 0.5, 9.0, 7.5, 9.5, 3.0]
colors = [GREEN if v < 0 else RED for v in vals]
bars = ax.bar(cats, vals, color=colors, width=0.6)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + (0.35 if v >= 0 else -0.75), f"{v:+.1f}%", ha="center", fontsize=8, fontweight="bold")
ax.axhline(0, color="#888888", lw=0.8)
ax.set_ylabel("Est. consumer price impact at full rate")
ax.set_title("Estimated Steady-State Price Impact by E-commerce Category (2033, our estimates)")
ax.set_ylim(-4, 12)
ax.tick_params(axis="x", labelsize=7)
despine(ax)
save(fig, "fig15_price_impact.png")

# ---------------------------------------------------------------- fig16 fiscal war phase-out
fig, ax = plt.subplots(figsize=(6.6, 3.1))
years = list(range(2025, 2034))
benefit = [100, 100, 100, 100, 90, 80, 70, 60, 0]
ax.step(years, benefit, where="post", color=RED, lw=2.2)
ax.fill_between(years, benefit, step="post", color=RED, alpha=0.12)
ax.set_xticks(years)
ax.set_ylabel("% of ICMS incentive value remaining")
ax.set_title("ICMS Incentives (Fiscal War) Phase Out with ICMS Itself by 2033")
ax.annotate("Compensation fund pays\ncertified benefits until 2032", xy=(2030, 70), xytext=(2026.2, 38),
            fontsize=8, color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY))
despine(ax)
save(fig, "fig16_fiscal_war.png")

# ---------------------------------------------------------------- fig17 software TAM
fig, ax = plt.subplots(figsize=(6.4, 3.2))
years = ["2025E", "2026E", "2027E", "2028E", "2029E", "2030E"]
base = [8.0, 8.6, 9.2, 9.9, 10.6, 11.3]
reform = [0.0, 1.4, 2.6, 3.2, 3.8, 4.5]
ax.bar(years, base, color=NAVY, label="Fiscal/tax software & services market (base)")
ax.bar(years, reform, bottom=base, color=GOLD, label="Reform-driven incremental spend")
for i, (b, r) in enumerate(zip(base, reform)):
    ax.text(i, b + r + 0.2, f"{b + r:.1f}", ha="center", fontweight="bold", fontsize=8.5)
ax.set_ylabel("R$ bn")
ax.legend(fontsize=8, loc="upper left")
ax.set_title("Brazil Tax-Tech Spend: Reform as a 'SPED Moment' for the Software Layer (our estimates)")
ax.set_ylim(0, 18.5)
despine(ax)
save(fig, "fig17_software_tam.png")

# ---------------------------------------------------------------- fig18 exposure/readiness matrix
fig, ax = plt.subplots(figsize=(7.2, 5.0))
players = {
    "Mercado Libre": (6.0, 8.8, GOLD),
    "Amazon BR": (5.3, 7.5, NAVY),
    "Shopee": (8.2, 6.7, ORANGE),
    "Magalu": (4.3, 8.1, "#0086D6"),
    "Casas Bahia": (4.4, 5.2, RED),
    "Americanas": (5.4, 4.0, "#C03030"),
    "Shein": (8.6, 5.6, "#444444"),
    "TikTok Shop": (7.8, 4.6, "#2BB3A3"),
    "AliExpress/Temu": (8.8, 4.2, "#777777"),
    "Nuvemshop ecosys.": (6.8, 6.2, GREEN),
    "B2B marketplaces": (3.2, 6.0, "#6A5ACD"),
}
for name, (x, y, c) in players.items():
    ax.scatter(x, y, s=240, color=c, edgecolor="white", zorder=3)
    ax.annotate(name, (x, y), textcoords="offset points", xytext=(0, 13), ha="center", fontsize=8, fontweight="bold")
ax.axvline(5.5, color="#999999", lw=0.9, ls="--"); ax.axhline(5.5, color="#999999", lw=0.9, ls="--")
ax.set_xlim(2, 10); ax.set_ylim(2.6, 10)
ax.set_xlabel("REFORM EXPOSURE → (Simples/long-tail seller mix, cross-border reliance, informality)")
ax.set_ylabel("REFORM READINESS → (fintech rails, fiscal services, compliance scale)")
ax.text(2.3, 9.6, "INSULATED COMPOUNDERS", fontsize=8.5, color=GREEN, fontweight="bold")
ax.text(7.0, 9.6, "ADAPT & CAPTURE", fontsize=8.5, color=NAVY, fontweight="bold")
ax.text(2.3, 2.9, "SLOW BURN", fontsize=8.5, color=GRAY, fontweight="bold")
ax.text(7.6, 2.9, "IN THE CROSSHAIRS", fontsize=8.5, color=RED, fontweight="bold")
ax.set_title("Our Tax-Reform Exposure vs. Readiness Matrix for Brazilian E-commerce")
save(fig, "fig18_matrix.png")

# ---------------------------------------------------------------- fig19 GMV sensitivity heatmap
fig, ax = plt.subplots(figsize=(6.8, 3.2))
attrition = [5, 10, 15, 20, 25]   # % of long-tail GMV at risk
recapture = [90, 75, 60]          # % recaptured by compliant sellers
data = np.array([[-(a * 0.30) * (1 - r / 100) for a in attrition] for r in recapture])
im = ax.imshow(data, cmap="RdYlGn_r", aspect="auto", vmin=-3.5, vmax=0)
for i in range(len(recapture)):
    for j in range(len(attrition)):
        ax.text(j, i, f"{data[i, j]:.1f}%", ha="center", va="center", fontsize=9, fontweight="bold")
ax.set_xticks(range(len(attrition))); ax.set_xticklabels([f"{a}%" for a in attrition])
ax.set_yticks(range(len(recapture))); ax.set_yticklabels([f"{r}%" for r in recapture])
ax.set_xlabel("Long-tail seller GMV disrupted in 2027-29 window")
ax.set_ylabel("Share recaptured by\ncompliant sellers/1P")
ax.set_title("Net Impact on Total Marketplace GMV: Formalization Shock Scenarios")
ax.grid(visible=False)
save(fig, "fig19_gmv_sensitivity.png")

# ---------------------------------------------------------------- fig20 trigger calendar
fig, ax = plt.subplots(figsize=(8.6, 3.6))
events = [
    ("Jan-26: IBS/CBS fields mandatory on e-invoices (NT 2025.002)", 2026.05),
    ("Sep-26: 1st Simples hybrid-regime election window", 2026.7),
    ("Jan-27: CBS at full rate; PIS/Cofins extinct; IS starts;\nsplit payment opt-in begins", 2027.05),
    ("2027-28: platform liability fully testable;\nfirst enforcement wave on long tail", 2027.6),
    ("Jan-29: IBS ramp starts (10%/yr of ICMS/ISS)", 2029.05),
    ("2030-31: split payment extends to cards;\nDC footprint re-optimization peaks", 2030.4),
    ("Jan-33: ICMS/ISS extinct; destination principle full;\nfiscal-war incentives gone", 2033.05),
]
ax.axhline(0, color=NAVY, lw=2)
for i, (txt, x) in enumerate(events):
    up = i % 2 == 0
    y = 1.3 if up else -1.3
    ax.plot([x, x], [0, y * 0.55], color=GRAY, lw=1)
    ax.scatter([x], [0], s=70, color=RED, zorder=3)
    ax.text(x, y, txt, ha="center", va="center", fontsize=7.0,
            bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=LGRAY))
ax.set_xlim(2025.6, 2033.9); ax.set_ylim(-2.3, 2.3)
ax.set_yticks([])
ax.set_xticks(range(2026, 2034))
ax.grid(visible=False)
despine(ax, all_=True)
ax.set_title("Investor Watch-List: Key Reform Triggers for E-commerce, 2026-2033")
save(fig, "fig20_triggers.png")

# ---------------------------------------------------------------- fig21 compliance cost U-curve
fig, ax = plt.subplots(figsize=(6.6, 3.1))
sizes = ["MEI /\nnano", "Simples\n< R$1mn", "Simples\nR$1-4.8mn", "Presumido\nR$5-78mn", "Lucro Real\n> R$78mn"]
pre = [0.4, 1.8, 2.4, 1.9, 1.1]
trans = [0.5, 2.9, 3.8, 2.8, 1.5]
post = [0.3, 1.6, 1.9, 1.3, 0.7]
x = np.arange(len(sizes)); w = 0.27
ax.bar(x - w, pre, w, color=GRAY, label="Today")
ax.bar(x, trans, w, color=RED, label="Transition peak (2026-29E)")
ax.bar(x + w, post, w, color=GREEN, label="Steady state (2033E+)")
ax.set_xticks(x); ax.set_xticklabels(sizes, fontsize=8)
ax.set_ylabel("Tax compliance cost, % of revenue")
ax.legend(fontsize=8)
ax.set_title("Compliance Cost Curve: Worse Before It Gets (Much) Better (our estimates)")
despine(ax)
save(fig, "fig21_compliance_cost.png")

# ---------------------------------------------------------------- fig22 crossborder
fig, ax = plt.subplots(figsize=(6.6, 3.2))
years = ["2021", "2022", "2023", "2024", "2025E"]
share = [6, 10, 15, 18, 20]
bars = ax.bar(years, share, color="#444444", width=0.55)
for b, v in zip(bars, share):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.4, f"{v}%", ha="center", fontweight="bold", fontsize=9)
ax.set_ylabel("% of Brazil e-commerce GMV")
ax.set_title("Cross-Border Platforms' Share of Brazil E-commerce Kept Growing Despite New Taxes")
ax.annotate("Aug-24: 20% duty on <US$50\n('taxa das blusinhas') + 17% ICMS", xy=(3, 18), xytext=(0.3, 19.5),
            fontsize=7.6, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
ax.set_ylim(0, 24)
despine(ax)
save(fig, "fig22_crossborder.png")

# ---------------------------------------------------------------- fig23 platform P&L bridge (MELI-style)
fig, ax = plt.subplots(figsize=(7.2, 3.3))
labels = ["Take rate\ntoday", "VAT on\ncommissions\n(creditable)", "Compliance &\ntech opex", "Fiscal services\n& fintech\nupside", "Long-tail\nseller churn", "Formalization\n& share gains", "Take rate\n2030E"]
vals = [16.0, 0.0, -0.25, 0.75, -0.45, 0.55, 16.6]
cum = [16.0]
for v in vals[1:-1]:
    cum.append(cum[-1] + v)
bottoms = [0, 16.0, cum[1] - 0.0, cum[1] - 0.25, cum[2], cum[3] - 0.45, 0]
fig.clf()
ax = fig.add_subplot(111)
running = 16.0
ax.bar(0, 16.0, color=NAVY, width=0.6)
ax.text(0, 16.3, "16.0%", ha="center", fontweight="bold", fontsize=8.5)
steps = [0.0, -0.25, 0.75, -0.45, 0.55]
for i, v in enumerate(steps, start=1):
    c = GREEN if v > 0 else (RED if v < 0 else GRAY)
    bottom = running if v >= 0 else running + v
    ax.bar(i, abs(v) if v != 0 else 0.04, bottom=bottom if v != 0 else running - 0.02, color=c, width=0.6)
    ax.text(i, running + max(v, 0) + 0.25, f"{v:+.2f}pp" if v != 0 else "neutral*", ha="center", fontsize=7.6, fontweight="bold", color=c)
    running += v
ax.bar(6, running, color=GOLD, width=0.6)
ax.text(6, running + 0.3, f"{running:.1f}%", ha="center", fontweight="bold", fontsize=8.5)
ax.set_xticks(range(7)); ax.set_xticklabels(labels, fontsize=6.8)
ax.set_ylim(0, 19.5)
ax.set_ylabel("Effective monetization, % of GMV")
ax.set_title("Illustrative Platform Monetization Bridge Through the Reform (our estimates)")
fig.text(0.12, -0.02, "*VAT on commissions is creditable for regular-regime sellers; the wedge applies only to the Simples/MEI long tail", fontsize=6.8, color=GRAY)
despine(ax)
save(fig, "fig23_platform_bridge.png")

# ---------------------------------------------------------------- fig24 readiness ranking bars
fig, ax = plt.subplots(figsize=(7.0, 4.0))
names = ["Mercado Libre", "Amazon BR", "Magalu", "Nuvemshop ecosys.", "Shopee", "B2B marketplaces", "Casas Bahia", "Shein", "TikTok Shop", "Americanas", "AliExpress/Temu"]
scores = [8.6, 7.7, 7.5, 6.4, 6.2, 6.0, 5.3, 4.9, 4.5, 4.2, 3.9]
colors = [GOLD, NAVY, "#0086D6", GREEN, ORANGE, "#6A5ACD", RED, "#444444", "#2BB3A3", "#C03030", "#777777"]
bars = ax.barh(names[::-1], scores[::-1], color=colors[::-1], height=0.62)
for b, v in zip(bars, scores[::-1]):
    ax.text(v + 0.1, b.get_y() + b.get_height() / 2, f"{v:.1f}", va="center", fontweight="bold", fontsize=8.5)
ax.set_xlim(0, 10)
ax.set_xlabel("Reform Readiness Score (0-10)")
ax.set_title("Our Tax-Reform Readiness Score — Platform Ranking")
ax.grid(axis="y", visible=False)
despine(ax)
save(fig, "fig24_readiness_ranking.png")

print("ALL FIGURES DONE")
