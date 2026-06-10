# Tax Reform Primer: The Great Replatforming of Brazilian E-commerce

Sell-side-style thematic report (June 2026) on the impacts of Brazil's consumption tax reform
(EC 132/2023, LC 214/2025, LC 227/2026) on the online marketplace ecosystem: sellers, platforms,
the seller-software layer, and the resulting market configuration.

- **Deliverable:** [`Brazil_Tax_Reform_Ecommerce_Primer.pdf`](Brazil_Tax_Reform_Ecommerce_Primer.pdf) (30 pages, 24 exhibits)
- `src/01..04_*.md` — report text (rendered in order)
- `src/figures.py` — generates all charts into `figures/`
- `src/build_pdf.py` — markdown → HTML → PDF (WeasyPrint)

## Rebuild

```bash
pip install matplotlib markdown weasyprint
python3 src/figures.py
python3 src/build_pdf.py
```

> Independent thematic research in equity-research format; exhibits marked "our estimates" are
> illustrative reconstructions from public data with stated assumptions. Not investment advice.
