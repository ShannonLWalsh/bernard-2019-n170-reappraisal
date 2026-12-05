#!/usr/bin/env python3
"""Illustrative Bayes factors: Bernard et al. (2019), pooled suggestive-posture inversion contrast.
Uses a normal likelihood and positive half-normal prior; NOT raw EEG data.
Original paper: pooled 95% CI [-0.50, 0.27] in its signed contrast convention;
we orient the test statistic toward the positive inversion-effect prediction.
"""
import csv
from pathlib import Path
from scipy.integrate import quad
from scipy.stats import halfnorm, norm
# CI span/2 centered near -0.115 microvolts. Flip sign for the positive inversion prediction.
y = 0.115
se = (0.27 - (-0.50)) / (2 * 1.96)
rows = []
for prior_sd in (1.71, 0.75, 0.50):
    m1 = quad(lambda theta: norm.pdf(y, theta, se) * halfnorm.pdf(theta, scale=prior_sd), 0, 20)[0]
    m0 = norm.pdf(y, 0, se)
    rows.append({'prior_sd_uV': prior_sd, 'observed_effect_uV': y, 'approx_se_uV': round(se,6),
                 'approx_BF10': round(m1 / m0, 4)})
    print(f'Prior SD {prior_sd:.2f} µV: approximate BF10 = {m1/m0:.4f}')
output = Path(__file__).resolve().parents[1] / 'data' / 'bayes_prior_sensitivity.csv'
output.parent.mkdir(parents=True, exist_ok=True)
with output.open('w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
