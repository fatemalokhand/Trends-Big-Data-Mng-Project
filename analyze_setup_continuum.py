from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import statsmodels.api as sm
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parent
BASE = ROOT / 'outputs' / 'phase3'
OUT = BASE / 'continuum'
OUT.mkdir(parents=True, exist_ok=True)
FEATURES = [f'{role}_{zone}' for role in ['attackers', 'defenders'] for zone in ['z1','z2','z4','z5']]

a = pd.read_csv(BASE / 'clustering' / 'high_visibility_cluster_assignments.csv')
b = pd.read_csv(BASE / 'outcomes' / 'cluster_outcome_dataset.csv')

assert a.corner_id.is_unique and b.corner_id.is_unique
assert set(a.corner_id) == set(b.corner_id)

d = a[['corner_id','cluster'] + FEATURES].merge(b.drop(columns='cluster'), on='corner_id', validate='one_to_one')
assert d[FEATURES].notna().all().all()
assert d.shot.isin([0,1]).all()

X = StandardScaler().fit_transform(d[FEATURES])

pca = PCA(n_components=1)
pc = pca.fit_transform(X).ravel()
load = pca.components_[0].copy()

# Orient positive scores toward deeper central positioning.
if sum(load[FEATURES.index(f'{r}_z5')] - load[FEATURES.index(f'{r}_z2')] for r in ['attackers','defenders']) < 0:
    pc, load = -pc, -load
d['pc1_sd'] = (pc - pc.mean()) / pc.std(ddof=1)
median = d.pc1_sd.median()

d['median_group'] = np.where(d.pc1_sd > median, 'Deep central', 'Goal-side central')
agree = d.median_group.eq(d.cluster_name)

assert set(d.cluster_name) == {'Deep central','Goal-side central'}
d['agrees_with_kmeans'] = agree

pd.DataFrame({'feature': FEATURES, 'pc1_loading': load}).to_csv(OUT/'pc1_loadings.csv',index=False)
d[['corner_id','competition','match_id','cluster','cluster_name','pc1_sd','median_group','agrees_with_kmeans','shot']].to_csv(OUT/'pc1_scores.csv',index=False)

pd.crosstab(d.cluster_name,d.median_group).to_csv(OUT/'median_split_agreement.csv')

fig, ax = plt.subplots(figsize=(8,5))
ax.hist(d.pc1_sd,bins=20,edgecolor='white')
ax.axvline(median,linestyle='--',color='black',label='Median')
ax.set(xlabel='PC1 (standard deviations; positive = deeper)',ylabel='Corners',title=f'Spatial setup continuum (n={len(d)})')
ax.legend(); fig.tight_layout(); fig.savefig(OUT/'pc1_histogram.png',dpi=200); plt.close(fig)

for c in ['competition','delivery_type','score_state']:
    d[c] = d[c].fillna('unknown').astype(str)

formula = 'shot ~ pc1_sd + C(competition) + C(delivery_type) + C(score_state)'

fit = smf.glm(formula,data=d,family=sm.families.Binomial()).fit(cov_type='cluster',cov_kwds={'groups':d.match_key})
lo,hi = fit.conf_int().loc['pc1_sd']
result = dict(n=int(fit.nobs),matches=d.match_key.nunique(),formula=formula,odds_ratio=np.exp(fit.params['pc1_sd']),ci_lower=np.exp(lo),ci_upper=np.exp(hi),p_value=fit.pvalues['pc1_sd'])

pd.DataFrame([result]).to_csv(OUT/'continuous_shot_regression.csv',index=False)

report = f'Corners: {len(d)}\nPC1 explained variance: {pca.explained_variance_ratio_[0]:.2%}\nMedian split agreement: {agree.sum()}/{len(d)} ({agree.mean():.2%})\nMedian ties: {(d.pc1_sd == median).sum()}\nAdjusted OR per SD: {result["odds_ratio"]:.4f} (95% CI {result["ci_lower"]:.4f}–{result["ci_upper"]:.4f}), p={result["p_value"]:.4f}\nMatches: {result["matches"]}\n'

(OUT/'continuum_report.txt').write_text(report+'\n'+str(fit.summary()),encoding='utf-8')
print(report)
