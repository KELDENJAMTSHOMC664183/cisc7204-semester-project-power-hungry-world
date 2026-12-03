"""Read-only verification of supplied report quantities. Run from the project root."""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent.parent
data = pd.read_csv(root / 'Datasets/analysis_country_year.csv', dtype={'code': str})
sectors = ['Industry', 'Transport', 'Residential', 'Services_Other']
world = data.groupby('year').FEC.sum()
codes = set(data.loc[data.year == 1990, 'code'])
panel = data[data.code.isin(codes)]
assert len(data) == 6932 and data.code.nunique() == 218
assert len(codes) == 179 and (panel.groupby('year').code.nunique() == 179).all()
assert round(world[1990], 3) == 8275.153
assert round(world[2022], 3) == 24936.331
assert round(100 * (world[2022] / world[1990] - 1), 2) == 201.34
fixed2022 = panel.loc[panel.year == 2022, 'FEC'].sum()
assert round(100 * (fixed2022 / world[1990] - 1), 2) == 184.62
for n, expected in [(10, 71.590), (30, 88.609)]:
    share = data[data.year == 2022].nlargest(n, 'FEC').FEC.sum() / world[2022] * 100
    assert round(share, 3) == expected
for year, expected in [(1990, [44.923, 1.266, 27.931, 25.880]),
                       (2022, [43.777, 1.923, 26.964, 27.336])]:
    totals = data[data.year == year][sectors].sum()
    assert list((100 * totals / totals.sum()).round(3)) == expected
delta = data[sectors].sum(axis=1) - data.FEC
assert (delta.abs() / data.FEC <= .01).all()
assert (delta.abs() > 1e-6).sum() == 9
assert round(delta.abs().max(), 3) == .223
print('PASS: supplied-table counts, panel, totals, growth, shares and tolerance checks.')
print('This is not a clean-environment or complete source/figure reproduction check.')
