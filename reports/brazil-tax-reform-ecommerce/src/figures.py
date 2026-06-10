"""Gera todas as figuras do relatório temático Reforma Tributária x Marketplaces (PT-BR)."""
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

def pt(v, dec=1):
    return f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")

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

# ---------------------------------------------------------------- fig01 complexidade
fig, ax = plt.subplots(figsize=(6.2, 3.0))
labels = ["Brasil", "Média\nAmérica Latina", "Média\nmundial", "Média\nOCDE", "Estônia\n(benchmark)"]
vals = [1501, 317, 234, 158, 50]
colors = [RED, GRAY, GRAY, NAVY, LGRAY]
bars = ax.bar(labels, vals, color=colors, width=0.62)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 28, pt(v, 0), ha="center", fontweight="bold", fontsize=9)
ax.set_ylabel("Horas por ano")
ax.set_title("Horas por Ano Gastas com Obrigações Tributárias (empresa de médio porte)")
ax.set_ylim(0, 1700)
despine(ax)
save(fig, "fig01_compliance_hours.png")

# ---------------------------------------------------------------- fig02 linha do tempo
fig, ax = plt.subplots(figsize=(8.6, 3.6))
rows = [
    ("PIS/Cofins (federal)", 2018, 2027, GRAY),
    ("IPI (federal)", 2018, 2027, GRAY),
    ("ICMS (estados)", 2018, 2033, GRAY),
    ("ISS (municípios)", 2018, 2033, GRAY),
    ("CBS @ 0,9% (teste)", 2026, 2027, GOLD),
    ("CBS alíquota cheia (~9,3%)", 2027, 2036, NAVY),
    ("IBS @ 0,1% (teste)", 2026, 2029, GOLD),
    ("Rampa do IBS: ICMS/ISS caem 10 p.p./ano", 2029, 2033, ORANGE),
    ("IBS alíquota cheia (~18,7%)", 2033, 2036, RED),
    ("Imposto Seletivo (IS)", 2027, 2036, "#6A5ACD"),
    ("Split payment (opcional→obrigatório)", 2027, 2036, GREEN),
]
ax.set_xlim(2025.4, 2036)
for i, (label, x0, x1, c) in enumerate(rows[::-1]):
    fade = dict(alpha=0.45) if c == GRAY else {}
    ax.barh(i, x1 - x0, left=x0, height=0.62, color=c, **fade)
    ax.text(x0 - 0.12, i, label, ha="right", va="center", fontsize=8)
ax.axvline(2026.45, color=RED, lw=1.2, ls="--")
ax.text(2026.5, len(rows) - 0.2, "ESTAMOS\nAQUI", color=RED, fontsize=8, fontweight="bold")
ax.set_yticks([])
ax.set_xticks(range(2026, 2037))
ax.set_xticklabels([str(y) for y in range(2026, 2037)], fontsize=8)
ax.set_title("A Transição 2026-2033: os Tributos Antigos Saem Enquanto o IVA Dual Entra")
ax.grid(axis="y", visible=False)
despine(ax, all_=True)
fig.subplots_adjust(left=0.30)
save(fig, "fig02_transition_timeline.png")

# ---------------------------------------------------------------- fig03 IVAs no mundo
fig, ax = plt.subplots(figsize=(6.4, 3.2))
pairs = [("Brasil (2033E)", 28.0), ("Hungria", 27.0), ("Finlândia", 25.5), ("Dinamarca", 25.0),
         ("Suécia", 25.0), ("Portugal", 23.0), ("Argentina", 21.0), ("Chile", 19.0),
         ("Colômbia", 19.0), ("Média OCDE", 19.2), ("México", 16.0)]
labels = [p[0] for p in pairs][::-1]
vals = [p[1] for p in pairs][::-1]
colors = [RED if "Brasil" in l else (NAVY if "OCDE" in l else LGRAY) for l in labels]
bars = ax.barh(labels, vals, color=colors, height=0.62)
for b, v in zip(bars, vals):
    ax.text(v + 0.3, b.get_y() + b.get_height() / 2, pt(v) + "%", va="center", fontsize=8,
            fontweight="bold" if v == 28.0 else "normal")
ax.set_xlim(0, 31)
ax.set_title("Alíquotas-Padrão de IVA: Brasil Rumo ao Topo do Ranking Global")
ax.grid(axis="y", visible=False)
despine(ax)
save(fig, "fig03_vat_rates_world.png")

# ---------------------------------------------------------------- fig04 tributos substituídos
fig, ax = plt.subplots(figsize=(5.4, 3.4))
parts = [("ICMS (27 legislações)", 780, RED), ("PIS/Cofins", 520, NAVY),
         ("ISS (5.570 municípios)", 125, GOLD), ("IPI", 75, GRAY)]
vals = [p[1] for p in parts]
ax.pie(vals, labels=[f"{p[0]}\nR${p[1]} bi" for p in parts], colors=[p[2] for p in parts],
       wedgeprops=dict(width=0.42, edgecolor="white"), autopct="%1.0f%%",
       pctdistance=0.79, textprops=dict(fontsize=8))
ax.text(0, 0, "~R$1,5 tri\n(~13% do PIB)\nmigra para\nCBS + IBS", ha="center", va="center",
        fontsize=9, fontweight="bold", color=NAVY)
ax.set_title("Receita de Tributos sobre Consumo Substituída (2024, R$ bi)")
save(fig, "fig04_taxes_replaced.png")

# ---------------------------------------------------------------- fig05 GMV histórico
fig, ax = plt.subplots(figsize=(6.6, 3.2))
years = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
gmv = [90, 145, 182, 215, 261, 330, 380, 428, 470, 516]
colors = [NAVY] * 7 + [LGRAY] * 3
bars = ax.bar([str(y) + ("E" if y > 2025 else "") for y in years], gmv, color=colors, width=0.66)
for b, v in zip(bars, gmv):
    ax.text(b.get_x() + b.get_width() / 2, v + 8, str(v), ha="center", fontsize=8)
ax.set_ylabel("R$ bi")
ax.set_title("GMV do E-commerce Brasileiro (R$ bi): R$380 bi Encontram um Novo Sistema Tributário")
ax.set_ylim(0, 580)
despine(ax)
save(fig, "fig05_ecommerce_gmv.png")

# ---------------------------------------------------------------- fig06 market share
fig, ax = plt.subplots(figsize=(6.4, 3.3))
players = ["Mercado\nLivre", "Shopee", "Amazon", "Magalu", "Shein", "Casas\nBahia", "TikTok\nShop", "Americanas", "Outros\n(cauda longa)"]
share = [36, 14, 10, 9, 5, 4, 1, 2, 19]
colors = [GOLD, ORANGE, NAVY, "#0086D6", "#444444", RED, "#25F4EE", RED, LGRAY]
bars = ax.bar(players, share, color=colors, width=0.62)
for b, v in zip(bars, share):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.5, f"{v}%", ha="center", fontsize=8, fontweight="bold")
ax.set_ylabel("% do GMV")
ax.set_title("Participação no GMV do E-commerce Brasil, 2025E (incl. plataformas cross-border)")
ax.set_ylim(0, 42)
despine(ax)
save(fig, "fig06_market_share.png")

# ---------------------------------------------------------------- fig07 mix de sellers
fig, ax = plt.subplots(figsize=(6.4, 3.2))
cats = ["MEI", "Simples\nNacional", "Lucro\nPresumido", "Lucro\nReal", "Não registrados\n(CPF/informais)"]
sellers = [24, 56, 11, 4, 5]
gmv3p = [4, 31, 22, 41, 2]
x = np.arange(len(cats)); w = 0.36
b1 = ax.bar(x - w / 2, sellers, w, color=NAVY, label="% dos sellers 3P ativos")
b2 = ax.bar(x + w / 2, gmv3p, w, color=RED, label="% do GMV 3P")
for bs in (b1, b2):
    for b in bs:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.0f}%", ha="center", fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=8)
ax.legend(loc="upper right", fontsize=8)
ax.set_title("Base de Sellers de Marketplace por Regime Tributário (nossas estimativas)")
ax.set_ylim(0, 64)
despine(ax)
save(fig, "fig07_seller_mix.png")

# ---------------------------------------------------------------- fig08 antes vs depois
fig, ax = plt.subplots(figsize=(8.4, 3.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
old = [("ICMS", "estados, 27 leis,\nST + DIFAL + guerra fiscal"),
       ("ISS", "5.570 legislações\nmunicipais s/ serviços"),
       ("PIS", "federal,\ncumulativo/não cum."),
       ("Cofins", "federal, ímã\nde litígios"),
       ("IPI", "federal,\nindústria")]
for i, (name, desc) in enumerate(old):
    y = 8.6 - i * 1.85
    ax.add_patch(FancyBboxPatch((0.2, y - 0.8), 2.6, 1.7, boxstyle="round,pad=0.06",
                                fc="#F2E3E6", ec=RED, lw=1))
    ax.text(1.5, y + 0.5, name, ha="center", fontweight="bold", fontsize=10, color=RED)
    ax.text(1.5, y - 0.35, desc, ha="center", fontsize=6.6, color="#555555")
ax.add_patch(FancyArrowPatch((3.1, 5), (4.6, 5), arrowstyle="-|>", mutation_scale=26, color=NAVY, lw=2.4))
ax.text(3.85, 5.45, "2026-33", ha="center", fontsize=8, color=NAVY, fontweight="bold")
new = [("CBS ≈ 9,3%", "IVA federal\n(substitui PIS/Cofins/IPI)", NAVY),
       ("IBS ≈ 18,7%", "IVA estadual+municipal\n(substitui ICMS/ISS)", RED),
       ("IS", "Imposto Seletivo sobre\nbens nocivos (excise)", GRAY)]
for i, (name, desc, c) in enumerate(new):
    y = 7.6 - i * 2.6
    ax.add_patch(FancyBboxPatch((4.8, y - 1.0), 3.0, 2.1, boxstyle="round,pad=0.06",
                                fc="white", ec=c, lw=1.6))
    ax.text(6.3, y + 0.6, name, ha="center", fontweight="bold", fontsize=11, color=c)
    ax.text(6.3, y - 0.45, desc, ha="center", fontsize=7.2, color="#555555")
feats = ["Crédito integral e imediato", "Princípio do destino (fim da guerra fiscal)",
         "Imposto 'por fora' em toda nota", "Split payment na liquidação",
         "Regras e obrigações nacionais uniformes", "Cashback para famílias de baixa renda"]
ax.text(9.05, 9.3, "Características de desenho", ha="center", fontweight="bold", fontsize=9, color=NAVY)
for i, f in enumerate(feats):
    ax.text(8.15, 8.55 - i * 0.95, "✓ " + f, fontsize=7.6, color="#333333")
ax.set_title("De Cinco Tributos Sobrepostos a um IVA Dual + Seletivo", fontsize=11, fontweight="bold")
save(fig, "fig08_old_vs_new.png")

# ---------------------------------------------------------------- fig09 split payment
fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.6))
for ax in axes:
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ax = axes[0]
ax.set_title("HOJE: o Seller Fica com o Float do Imposto", fontsize=9.5, fontweight="bold", color=GRAY)
boxes = [("Consumidor paga\nR$128", 0.3, 7.6, GRAY), ("Plataforma/adquirente\nliquida em D+2-30", 3.6, 7.6, GRAY),
         ("Seller recebe\nR$128 menos tarifas", 6.9, 7.6, NAVY),
         ("Seller paga impostos\n~dia 25 de M+1", 6.9, 3.2, RED)]
for txt, x, y, c in boxes:
    ax.add_patch(FancyBboxPatch((x, y - 0.9), 2.8, 1.8, boxstyle="round,pad=0.06", fc="white", ec=c, lw=1.4))
    ax.text(x + 1.4, y, txt, ha="center", va="center", fontsize=7.4)
ax.add_patch(FancyArrowPatch((3.15, 7.6), (3.55, 7.6), arrowstyle="-|>", mutation_scale=15, color=GRAY))
ax.add_patch(FancyArrowPatch((6.45, 7.6), (6.85, 7.6), arrowstyle="-|>", mutation_scale=15, color=GRAY))
ax.add_patch(FancyArrowPatch((8.3, 6.6), (8.3, 4.2), arrowstyle="-|>", mutation_scale=15, color=RED))
ax.text(4.3, 5.0, "30-55 dias de float\nfinanciam o capital de\ngiro do seller hoje", fontsize=7.4, color=RED, ha="center")
ax = axes[1]
ax.set_title("2027+: o Split Payment Elimina o Float", fontsize=9.5, fontweight="bold", color=NAVY)
boxes = [("Consumidor paga\nR$128", 0.3, 7.6, GRAY), ("Trilho de pagamento\nsepara na liquidação", 3.6, 7.6, NAVY),
         ("Seller recebe\nR$100 líquido", 6.9, 7.6, NAVY), ("Fisco recebe R$28\nem tempo real", 6.9, 3.2, GREEN)]
for txt, x, y, c in boxes:
    ax.add_patch(FancyBboxPatch((x, y - 0.9), 2.8, 1.8, boxstyle="round,pad=0.06", fc="white", ec=c, lw=1.4))
    ax.text(x + 1.4, y, txt, ha="center", va="center", fontsize=7.4)
ax.add_patch(FancyArrowPatch((3.15, 7.6), (3.55, 7.6), arrowstyle="-|>", mutation_scale=15, color=GRAY))
ax.add_patch(FancyArrowPatch((6.45, 7.6), (6.85, 7.6), arrowstyle="-|>", mutation_scale=15, color=NAVY))
ax.add_patch(FancyArrowPatch((5.0, 6.6), (6.85, 3.6), arrowstyle="-|>", mutation_scale=15, color=GREEN))
ax.text(3.0, 4.4, "Pix e boleto primeiro;\ncartões em fases seguintes", fontsize=7.4, color=GREEN, ha="center")
fig.suptitle("Split Payment: o Fim do Float Tributário no E-commerce Brasileiro", fontsize=11, fontweight="bold", y=1.02)
save(fig, "fig09_split_payment.png")

# ---------------------------------------------------------------- fig10 árvore de responsabilidade
fig, ax = plt.subplots(figsize=(8.6, 4.0))
ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")
def node(x, y, w, h, text, c, fs=7.8, fc="white"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.06", fc=fc, ec=c, lw=1.4))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs)
def arrow(x0, y0, x1, y1, label="", c=GRAY):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=14, color=c, lw=1.2))
    if label:
        ax.text((x0 + x1) / 2 + 0.12, (y0 + y1) / 2 + 0.18, label, fontsize=7.2, color=c, fontweight="bold")
node(6, 9.0, 5.8, 1.3, "Venda intermediada por plataforma digital\n(plataforma controla pagamento, termos ou entrega — LC 214, art. 22)", NAVY, 8)
node(2.6, 6.4, 3.6, 1.1, "Fornecedor no exterior\n(venda cross-border)", GRAY)
node(9.4, 6.4, 3.8, 1.1, "Fornecedor nacional", GRAY)
arrow(4.6, 8.3, 3.1, 7.0); arrow(7.4, 8.3, 8.9, 7.0)
node(2.6, 3.6, 4.0, 1.5, "PLATAFORMA PAGA COMO SUBSTITUTA\nresponsável pelo IBS/CBS da operação\n(independentemente do seller)", RED, 7.4, "#FBEDEF")
arrow(2.6, 5.8, 2.6, 4.4)
node(7.6, 4.2, 3.4, 1.1, "Seller emite documento fiscal\ne é contribuinte registrado?", NAVY)
arrow(9.4, 5.8, 8.2, 4.8)
node(5.9, 1.6, 3.4, 1.3, "Plataforma NÃO responsável;\nsplit payment liquida o imposto", GREEN, 7.4)
node(10.4, 1.6, 3.4, 1.3, "PLATAFORMA SOLIDARIAMENTE\nRESPONSÁVEL pelo IBS/CBS", RED, 7.4, "#FBEDEF")
arrow(6.9, 3.6, 6.3, 2.3, "SIM", GREEN); arrow(8.6, 3.6, 9.8, 2.3, "NÃO", RED)
ax.set_title("Responsabilidade das Plataformas na LC 214/2025 (ajustada pela LC 227/2026)", fontsize=11, fontweight="bold")
save(fig, "fig10_liability_tree.png")

# ---------------------------------------------------------------- fig11 gap de crédito
fig, ax = plt.subplots(figsize=(6.4, 3.1))
cats = ["Seller regime\nregular", "Simples —\nopção híbrida", "Simples —\ndentro do DAS", "MEI"]
vals = [28.0, 28.0, 8.0, 0.0]
colors = [NAVY, GREEN, ORANGE, RED]
bars = ax.bar(cats, vals, color=colors, width=0.58)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.6, f"R${v:.0f}", ha="center", fontweight="bold", fontsize=9)
ax.set_ylabel("Crédito por R$100 de compra (R$)")
ax.set_title("O Gap de Crédito B2B: Crédito de IBS/CBS Gerado ao Comprador PJ por R$100")
ax.set_ylim(0, 33)
despine(ax)
save(fig, "fig11_credit_gap.png")

# ---------------------------------------------------------------- fig12 arquétipos de seller
fig, ax = plt.subplots(figsize=(7.0, 3.3))
archetypes = ["Revenda eletrônicos\n(Lucro Real, ST hoje)", "Marca de moda\n(Simples, B2C)", "Casa & decoração\n(Presumido, interestadual)", "Beleza\n(Simples, ex-ST)", "Serviços digitais\n(Presumido)"]
pre = [4.0, 12.0, 8.0, 10.0, 22.0]
post = [5.1, 11.6, 9.2, 11.8, 16.5]
x = np.arange(len(archetypes)); w = 0.36
b1 = ax.bar(x - w / 2, pre, w, color=GRAY, label="Margem antes de IR hoje (%)")
b2 = ax.bar(x + w / 2, post, w, color=RED, label="Margem pós-reforma (%, regime pleno 2033)")
for bs in (b1, b2):
    for b in bs:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.25, pt(b.get_height()), ha="center", fontsize=7.6)
ax.set_xticks(x); ax.set_xticklabels(archetypes, fontsize=7.2)
ax.legend(fontsize=8)
ax.set_title("Caminhada de Margem Ilustrativa por Arquétipo de Seller (nossas estimativas)")
despine(ax)
save(fig, "fig12_seller_archetypes.png")

# ---------------------------------------------------------------- fig13 capital de giro
fig, ax = plt.subplots(figsize=(6.4, 3.1))
cats = ["Seller com recolhimento\nmensal (hoje)", "Split payment\n(2027+)"]
float_days = [38, 0]
bars = ax.bar(cats, float_days, color=[NAVY, RED], width=0.45)
for b, v in zip(bars, float_days):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.8, f"{v} dias", ha="center", fontweight="bold")
ax.set_ylabel("Dias médios de float tributário")
ax2 = ax.twinx()
ax2.set_ylabel("Necessidade de capital de giro, % das vendas anualizadas", fontsize=7.2, color=RED)
ax2.set_ylim(0, 4.4)
ax2.plot([0, 1], [2.9, 0], color=RED, marker="o", lw=1.5)
ax2.text(0.5, 1.7, "≈ 2,9% das vendas em\nnecessidade extra de capital de giro", color=RED, fontsize=8, ha="center")
ax2.grid(visible=False)
ax.set_title("O Choque de Capital de Giro do Split Payment para o Seller Médio")
ax.set_ylim(0, 44)
despine(ax)
save(fig, "fig13_working_capital.png")

# ---------------------------------------------------------------- fig14 cunha no take rate
fig, ax = plt.subplots(figsize=(6.8, 3.3))
labels = ["Comissão\nhoje (16,0%)", "ISS+PIS/Cofins\nembutidos hoje", "Comissão\nsem imposto", "+ IBS/CBS\n@28% s/ tarifa", "Custo p/ seller\nque credita\n(regular/híbrido)", "Custo p/ seller\ndo Simples\n(sem crédito)"]
ax.bar(0, 16.0, color=GRAY, width=0.6)
ax.bar(1, 16.0 * 0.1165, color=LGRAY, width=0.6)
ax.bar(2, 14.14, color=NAVY, width=0.6)
ax.bar(3, 14.14 * 0.28, bottom=14.14, color=GOLD, width=0.6)
ax.bar(4, 14.14, color=GREEN, width=0.6)
ax.bar(5, 18.1, color=RED, width=0.6)
vals = [16.0, 1.9, 14.1, 18.1, 14.1, 18.1]
for i, v in enumerate(vals):
    yy = v + 0.35 if i != 3 else 18.1 + 0.35
    ax.text(i, yy, pt(v) + "%", ha="center", fontweight="bold", fontsize=8.5)
ax.set_xticks(range(6)); ax.set_xticklabels(labels, fontsize=7.0)
ax.set_ylabel("% do GMV")
ax.set_title("A Cunha no Take Rate: a Mesma Comissão de 16% Vira Dois Custos Muito Diferentes")
ax.set_ylim(0, 22)
despine(ax)
save(fig, "fig14_take_rate_wedge.png")

# ---------------------------------------------------------------- fig15 impacto de preço por categoria
fig, ax = plt.subplots(figsize=(6.8, 3.3))
cats = ["Eletrônicos\n(sellers regulares)", "Eletro-\ndomésticos", "Moda\n(peso Simples)", "Beleza\n(ex-ST)", "Livros\n(perdem imunidade)", "Bens digitais\ne serviços", "Serviços de\nplataforma/ads", "Encomendas\ncross-border"]
vals = [-1.5, -1.0, 1.5, 0.5, 9.0, 7.5, 9.5, 3.0]
colors = [GREEN if v < 0 else RED for v in vals]
bars = ax.bar(cats, vals, color=colors, width=0.6)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + (0.35 if v >= 0 else -0.75), ("+" if v > 0 else "") + pt(v) + "%", ha="center", fontsize=8, fontweight="bold")
ax.axhline(0, color="#888888", lw=0.8)
ax.set_ylabel("Impacto estimado no preço ao consumidor")
ax.set_title("Impacto de Preço Estimado por Categoria em Regime Pleno (2033, nossas estimativas)")
ax.set_ylim(-4, 12)
ax.tick_params(axis="x", labelsize=7)
despine(ax)
save(fig, "fig15_price_impact.png")

# ---------------------------------------------------------------- fig16 guerra fiscal
fig, ax = plt.subplots(figsize=(6.6, 3.1))
years = list(range(2025, 2034))
benefit = [100, 100, 100, 100, 90, 80, 70, 60, 0]
ax.step(years, benefit, where="post", color=RED, lw=2.2)
ax.fill_between(years, benefit, step="post", color=RED, alpha=0.12)
ax.set_xticks(years)
ax.set_ylabel("% do valor do incentivo de ICMS remanescente")
ax.set_title("Incentivos de ICMS (Guerra Fiscal) Desaparecem Junto com o Próprio ICMS até 2033")
ax.annotate("Fundo de compensação paga\nbenefícios certificados até 2032", xy=(2030, 70), xytext=(2026.2, 38),
            fontsize=8, color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY))
despine(ax)
save(fig, "fig16_fiscal_war.png")

# ---------------------------------------------------------------- fig17 TAM de software
fig, ax = plt.subplots(figsize=(6.4, 3.2))
years = ["2025E", "2026E", "2027E", "2028E", "2029E", "2030E"]
base = [8.0, 8.6, 9.2, 9.9, 10.6, 11.3]
reform = [0.0, 1.4, 2.6, 3.2, 3.8, 4.5]
ax.bar(years, base, color=NAVY, label="Mercado de software/serviços fiscais (base)")
ax.bar(years, reform, bottom=base, color=GOLD, label="Gasto incremental gerado pela reforma")
for i, (b, r) in enumerate(zip(base, reform)):
    ax.text(i, b + r + 0.2, pt(b + r), ha="center", fontweight="bold", fontsize=8.5)
ax.set_ylabel("R$ bi")
ax.legend(fontsize=8, loc="upper left")
ax.set_title("Gasto com Tax-Tech no Brasil: a Reforma como 'Momento SPED' (nossas estimativas)")
ax.set_ylim(0, 18.5)
despine(ax)
save(fig, "fig17_software_tam.png")

# ---------------------------------------------------------------- fig18 matriz exposição/preparo
fig, ax = plt.subplots(figsize=(7.2, 5.0))
players = {
    "Mercado Livre": (6.0, 8.8, GOLD),
    "Amazon BR": (5.3, 7.5, NAVY),
    "Shopee": (8.2, 6.7, ORANGE),
    "Magalu": (4.3, 8.1, "#0086D6"),
    "Casas Bahia": (4.4, 5.2, RED),
    "Americanas": (5.4, 4.0, "#C03030"),
    "Shein": (8.6, 5.6, "#444444"),
    "TikTok Shop": (7.8, 4.6, "#2BB3A3"),
    "AliExpress/Temu": (8.8, 4.2, "#777777"),
    "Ecossist. Nuvemshop": (6.8, 6.2, GREEN),
    "Marketplaces B2B": (3.2, 6.0, "#6A5ACD"),
}
for name, (x, y, c) in players.items():
    ax.scatter(x, y, s=240, color=c, edgecolor="white", zorder=3)
    ax.annotate(name, (x, y), textcoords="offset points", xytext=(0, 13), ha="center", fontsize=8, fontweight="bold")
ax.axvline(5.5, color="#999999", lw=0.9, ls="--"); ax.axhline(5.5, color="#999999", lw=0.9, ls="--")
ax.set_xlim(2, 10); ax.set_ylim(2.6, 10)
ax.set_xlabel("EXPOSIÇÃO À REFORMA → (mix Simples/cauda longa, dependência cross-border, informalidade)")
ax.set_ylabel("PREPARO PARA A REFORMA → (trilhos fintech, serviços fiscais, escala de compliance)")
ax.text(2.3, 9.6, "COMPOUNDERS PROTEGIDOS", fontsize=8.5, color=GREEN, fontweight="bold")
ax.text(7.2, 9.6, "ADAPTAR E CAPTURAR", fontsize=8.5, color=NAVY, fontweight="bold")
ax.text(2.3, 2.9, "FOGO BRANDO", fontsize=8.5, color=GRAY, fontweight="bold")
ax.text(7.7, 2.9, "NA LINHA DE TIRO", fontsize=8.5, color=RED, fontweight="bold")
ax.set_title("Nossa Matriz Exposição vs. Preparo para a Reforma no E-commerce Brasileiro")
save(fig, "fig18_matrix.png")

# ---------------------------------------------------------------- fig19 sensibilidade de GMV
fig, ax = plt.subplots(figsize=(6.8, 3.2))
attrition = [5, 10, 15, 20, 25]
recapture = [90, 75, 60]
data = np.array([[-(a * 0.30) * (1 - r / 100) for a in attrition] for r in recapture])
im = ax.imshow(data, cmap="RdYlGn_r", aspect="auto", vmin=-3.5, vmax=0)
for i in range(len(recapture)):
    for j in range(len(attrition)):
        ax.text(j, i, pt(data[i, j]) + "%", ha="center", va="center", fontsize=9, fontweight="bold")
ax.set_xticks(range(len(attrition))); ax.set_xticklabels([f"{a}%" for a in attrition])
ax.set_yticks(range(len(recapture))); ax.set_yticklabels([f"{r}%" for r in recapture])
ax.set_xlabel("GMV de cauda longa disrompido na janela 2027-29")
ax.set_ylabel("Parcela recapturada por\nsellers regulares/1P")
ax.set_title("Impacto Líquido no GMV Total de Marketplaces: Cenários de Choque de Formalização")
ax.grid(visible=False)
save(fig, "fig19_gmv_sensitivity.png")

# ---------------------------------------------------------------- fig20 calendário de gatilhos
fig, ax = plt.subplots(figsize=(8.6, 3.6))
events = [
    ("Jan-26: campos IBS/CBS obrigatórios\nnas notas fiscais (NT 2025.002)", 2026.05),
    ("Set-26: 1ª janela de opção pelo\nregime híbrido do Simples", 2026.7),
    ("Jan-27: CBS cheia; fim do PIS/Cofins; IS estreia;\nsplit payment opt-in começa", 2027.05),
    ("2027-28: responsabilidade das plataformas testável;\n1ª onda de enforcement na cauda longa", 2027.6),
    ("Jan-29: começa a rampa do IBS\n(10%/ano do ICMS/ISS)", 2029.05),
    ("2030-31: split payment chega aos cartões;\npico da reotimização de CDs", 2030.4),
    ("Jan-33: fim de ICMS/ISS; princípio do destino\npleno; fim dos incentivos da guerra fiscal", 2033.05),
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
ax.set_title("Watch-List do Investidor: Principais Gatilhos da Reforma para o E-commerce, 2026-2033")
save(fig, "fig20_triggers.png")

# ---------------------------------------------------------------- fig21 curva de custo de compliance
fig, ax = plt.subplots(figsize=(6.6, 3.1))
sizes = ["MEI /\nnano", "Simples\n< R$1 mi", "Simples\nR$1-4,8 mi", "Presumido\nR$5-78 mi", "Lucro Real\n> R$78 mi"]
pre = [0.4, 1.8, 2.4, 1.9, 1.1]
trans = [0.5, 2.9, 3.8, 2.8, 1.5]
post = [0.3, 1.6, 1.9, 1.3, 0.7]
x = np.arange(len(sizes)); w = 0.27
ax.bar(x - w, pre, w, color=GRAY, label="Hoje")
ax.bar(x, trans, w, color=RED, label="Pico da transição (2026-29E)")
ax.bar(x + w, post, w, color=GREEN, label="Regime permanente (2033E+)")
ax.set_xticks(x); ax.set_xticklabels(sizes, fontsize=8)
ax.set_ylabel("Custo de compliance, % da receita")
ax.legend(fontsize=8)
ax.set_title("Curva de Custo de Compliance: Piora Antes de Melhorar (Muito) (nossas estimativas)")
despine(ax)
save(fig, "fig21_compliance_cost.png")

# ---------------------------------------------------------------- fig22 cross-border
fig, ax = plt.subplots(figsize=(6.6, 3.2))
years = ["2021", "2022", "2023", "2024", "2025E"]
share = [6, 10, 15, 18, 20]
bars = ax.bar(years, share, color="#444444", width=0.55)
for b, v in zip(bars, share):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.4, f"{v}%", ha="center", fontweight="bold", fontsize=9)
ax.set_ylabel("% do GMV do e-commerce Brasil")
ax.set_title("A Participação das Plataformas Cross-Border Seguiu Crescendo Apesar dos Novos Impostos")
ax.annotate("Ago-24: 20% de imposto de importação até US$50\n('taxa das blusinhas') + ICMS de 17%", xy=(3, 18), xytext=(0.2, 19.8),
            fontsize=7.4, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
ax.set_ylim(0, 24)
despine(ax)
save(fig, "fig22_crossborder.png")

# ---------------------------------------------------------------- fig23 bridge da plataforma
fig, ax = plt.subplots(figsize=(7.2, 3.3))
labels = ["Take rate\nhoje", "IVA sobre\ncomissões\n(creditável)", "Opex de\ncompliance\n& tech", "Serviços fiscais\n& fintech", "Churn da\ncauda longa", "Formalização &\nganho de share", "Take rate\n2030E"]
running = 16.0
ax.bar(0, 16.0, color=NAVY, width=0.6)
ax.text(0, 16.3, "16,0%", ha="center", fontweight="bold", fontsize=8.5)
steps = [0.0, -0.25, 0.75, -0.45, 0.55]
for i, v in enumerate(steps, start=1):
    c = GREEN if v > 0 else (RED if v < 0 else GRAY)
    bottom = running if v >= 0 else running + v
    ax.bar(i, abs(v) if v != 0 else 0.04, bottom=bottom if v != 0 else running - 0.02, color=c, width=0.6)
    lbl = ("+" if v > 0 else "") + pt(v, 2) + " p.p." if v != 0 else "neutro*"
    ax.text(i, running + max(v, 0) + 0.25, lbl, ha="center", fontsize=7.6, fontweight="bold", color=c)
    running += v
ax.bar(6, running, color=GOLD, width=0.6)
ax.text(6, running + 0.3, pt(running) + "%", ha="center", fontweight="bold", fontsize=8.5)
ax.set_xticks(range(7)); ax.set_xticklabels(labels, fontsize=6.8)
ax.set_ylim(0, 19.5)
ax.set_ylabel("Monetização efetiva, % do GMV")
ax.set_title("Bridge Ilustrativo de Monetização da Plataforma ao Longo da Reforma (nossas estimativas)")
fig.text(0.12, -0.02, "*O IVA sobre comissões é creditável para sellers do regime regular; a cunha recai apenas sobre a cauda longa Simples/MEI", fontsize=6.8, color=GRAY)
despine(ax)
save(fig, "fig23_platform_bridge.png")

# ---------------------------------------------------------------- fig24 ranking de preparo
fig, ax = plt.subplots(figsize=(7.0, 4.0))
names = ["Mercado Livre", "Amazon BR", "Magalu", "Ecossist. Nuvemshop", "Shopee", "Marketplaces B2B", "Casas Bahia", "Shein", "TikTok Shop", "Americanas", "AliExpress/Temu"]
scores = [8.6, 7.7, 7.5, 6.4, 6.2, 6.0, 5.3, 4.9, 4.5, 4.2, 3.9]
colors = [GOLD, NAVY, "#0086D6", GREEN, ORANGE, "#6A5ACD", RED, "#444444", "#2BB3A3", "#C03030", "#777777"]
bars = ax.barh(names[::-1], scores[::-1], color=colors[::-1], height=0.62)
for b, v in zip(bars, scores[::-1]):
    ax.text(v + 0.1, b.get_y() + b.get_height() / 2, pt(v), va="center", fontweight="bold", fontsize=8.5)
ax.set_xlim(0, 10)
ax.set_xlabel("Score de Preparo para a Reforma (0-10)")
ax.set_title("Nosso Score de Preparo para a Reforma — Ranking de Plataformas")
ax.grid(axis="y", visible=False)
despine(ax)
save(fig, "fig24_readiness_ranking.png")

# ---------------------------------------------------------------- fig25 custo de canal D2C
fig, ax = plt.subplots(figsize=(7.0, 3.3))
routes = ["Rota tradicional\n(distribuidor → varejo)", "Flagship em\nmarketplace (3P oficial)", "D2C site próprio\n(brand.com)"]
hoje = [52.0, 38.0, 34.0]
pos = [50.0, 35.0, 29.0]
x = np.arange(len(routes)); w = 0.36
b1 = ax.bar(x - w / 2, hoje, w, color=GRAY, label="Hoje")
b2 = ax.bar(x + w / 2, pos, w, color=RED, label="Pós-reforma (2033E)")
for bs in (b1, b2):
    for b in bs:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.7, pt(b.get_height(), 0) + "%", ha="center", fontsize=8.5, fontweight="bold")
deltas = ["-2 p.p.", "-3 p.p.", "-5 p.p."]
for i, d in enumerate(deltas):
    ax.text(i, 12, d, ha="center", fontsize=9, fontweight="bold", color=GREEN if i == 2 else NAVY)
ax.set_xticks(x); ax.set_xticklabels(routes, fontsize=8)
ax.set_ylabel("Custo total de canal, % do preço ao consumidor")
ax.legend(fontsize=8)
ax.set_title("Custo de Servir por Rota ao Mercado: a Reforma Barateia Mais o Canal Direto (ilustrativo)")
ax.set_ylim(0, 60)
despine(ax)
save(fig, "fig25_d2c_channel_cost.png")

# ---------------------------------------------------------------- fig26 cenários D2C da indústria
fig, ax = plt.subplots(figsize=(7.0, 3.3))
scen = ["Hoje\n(2025)", "Cenário A\nAceleração D2C\n(prob. ~45%)", "Cenário B\nOficialização\nhíbrida (~40%)", "Cenário C\nRecuo ao B2B\n(~15%)"]
vals = [12, 25, 18, 10]
colors = [GRAY, GREEN, NAVY, RED]
bars = ax.bar(scen, vals, color=colors, width=0.55)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.5, f"{v}%", ha="center", fontweight="bold", fontsize=9.5)
ax.set_ylabel("% das vendas on-line de marcas\nfeitas em canais próprios/controlados")
ax.set_title("Participação do D2C nas Vendas On-line das Marcas em 2033E, por Cenário (nossas estimativas)")
ax.set_ylim(0, 30)
ax.tick_params(axis="x", labelsize=7.6)
despine(ax)
save(fig, "fig26_d2c_scenarios.png")

print("ALL FIGURES DONE")
