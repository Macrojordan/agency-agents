# Primer da Reforma Tributária: O Grande "Replatforming" do E-commerce Brasileiro

Relatório temático em formato sell-side (junho/2026) sobre os impactos da reforma tributária do
consumo (EC 132/2023, LC 214/2025, LC 227/2026) no ecossistema de marketplaces: sellers,
plataformas, indústria/marcas (cenários D2C), camada de software e a configuração de mercado
resultante.

- **Entregável (PT-BR):** [`Primer_Reforma_Tributaria_Ecommerce_BR.pdf`](Primer_Reforma_Tributaria_Ecommerce_BR.pdf) (34 páginas, 32 quadros)
- Versão original em inglês (sem a Parte VI — Indústria): [`Brazil_Tax_Reform_Ecommerce_Primer_EN.pdf`](Brazil_Tax_Reform_Ecommerce_Primer_EN.pdf)
- `src/01..04_*.md` — texto do relatório (renderizado em ordem; `035_industria.md` é a Parte VI)
- `src/figures.py` — gera todos os gráficos em `figures/`
- `src/build_pdf.py` — markdown → HTML → PDF (WeasyPrint)

## Rebuild

```bash
pip install matplotlib markdown weasyprint
python3 src/figures.py
python3 src/build_pdf.py
```

> Research temático independente em formato de equity research; quadros marcados "nossas
> estimativas" são reconstruções ilustrativas de dados públicos com premissas declaradas.
> Não constitui recomendação de investimento.
