from pathlib import Path
import pandas as pd


ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'outputs/phase3/outcomes'


def main():
    d = pd.read_csv(OUT / 'cluster_outcome_dataset.csv')
    r = pd.read_csv(OUT / 'cluster_logistic_regression.csv').set_index('model').loc['adjusted']
    p = d.loc[d.cluster.eq(0),'shot'].mean()

    def risk(o): return o*p/(1 - p + o * p)

    result = {'reference_shot_rate':p,'odds_ratio':r.odds_ratio,'or_ci_lower':r.ci_lower,'or_ci_upper':r.ci_upper,'illustrative_difference_pp':100*(risk(r.odds_ratio)-p),'illustrative_lower_pp':100*(risk(r.ci_lower)-p),'illustrative_upper_pp':100*(risk(r.ci_upper)-p)}
    
    pd.DataFrame([result]).to_csv(OUT / 'cluster_effect_interpretation.csv',index = False)
    
    print(pd.Series(result).to_string())

if __name__=='__main__': main()
