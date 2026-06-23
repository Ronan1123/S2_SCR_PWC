# data/

Input and output data live here. **Nothing in `input/` or `output/` is
committed** (see `.gitignore`) — never put real policyholder or solvency data
under version control.

## input/
Place your Excel/CSV files here plus a `manifest.yaml` that maps logical table
names (used by the modules) to files and Excel sheets. Example:

```yaml
valuation_date: 2025-12-31
reporting_currency: EUR
tables:
  equity_exposures: { file: market.xlsx, sheet: Equity }
  bond_exposures:   { file: market.xlsx, sheet: Bonds }
  property_assets:  { file: market.xlsx, sheet: Property }
  life_policies:    { file: life.csv }
  reinsurance:      { file: counterparty.xlsx, sheet: Type1 }
```

A copy of this example lives at `input/manifest.example.yaml`.

## output/
The runner writes `scr_result_<valuation_date>.json` here.
