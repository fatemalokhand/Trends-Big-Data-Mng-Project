from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.stats.proportion import proportion_confint

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'outputs/phase3/outcomes'


def main():
    d = pd.read_csv(OUT / 'cluster_outcome_dataset.csv')
    assert d.corner_id.is_unique

    d = d[d.delivery_type.isin(['inswinging','outswinging'])]
    t = d.groupby(['cluster_name','delivery_type']).agg(n = ('corner_id','size'),shots = ('shot','sum'),goals = ('any_goal','sum'),mean_xg = ('total_xg','mean')).reset_index()
    
    t['shot_rate'] = t.shots / t.n; t['goal_rate'] = t.goals / t.n
    t['ci_lower'],t['ci_upper'] = proportion_confint(t.shots,t.n,method='wilson')
    t.to_csv(OUT/'combined_corner_routines.csv',index = False)

    fig,ax = plt.subplots(figsize = (9,5)); x = np.arange(len(t)); ax.bar(x,t.shot_rate * 100,yerr = np.array([t.shot_rate-t.ci_lower,t.ci_upper-t.shot_rate]) * 100, capsize = 5)
    ax.set_xticks(x,[f'{r.cluster_name}\n{r.delivery_type}\n(n={r.n})' 
                     for r in t.itertuples()]); ax.set_ylabel('Shot rate (%)'); ax.set_title('Combined setup and delivery routines (95% Wilson intervals)'); fig.tight_layout(); fig.savefig(OUT / 'combined_corner_routines.png',dpi = 200); plt.close(fig)
    print(t.to_string(index = False))

if __name__=='__main__': main()
