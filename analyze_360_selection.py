from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'outputs'
DEST = OUT / 'phase3' / 'selection_bias'

def main():
    DEST.mkdir(parents = True, exist_ok = True)

    corners = pd.read_csv(OUT / 'corners.csv')
    frames = pd.read_csv(OUT / 'corner_360_features.csv')
    setup = pd.read_csv(OUT / 'phase3/corner_setup_features.csv')
    clusters = pd.read_csv(OUT / 'phase3/clustering/high_visibility_cluster_assignments.csv')

    for table in (corners, frames, setup, clusters):
        assert table.corner_id.is_unique, 'Duplicate corner IDs'

    df = corners.merge(frames[['corner_id','has_360']], on ='corner_id', how ='left', validate ='one_to_one')

    assert df.has_360.notna().all(), 'Missing availability records'
    df['overall_visible'] = df.corner_id.isin(setup.corner_id)
    df['clustered'] = df.corner_id.isin(clusters.corner_id)

    passes = df[df.corner_kind.eq('pass')].copy()
    assert passes.delivery_type.notna().all(), 'Missing pass delivery types'
    assert set(clusters.corner_id) <= set(setup.corner_id) <= set(passes.loc[passes.has_360.eq(1),'corner_id'])

    stages = {'All passes': passes, '360 available': passes[passes.has_360.eq(1)], 'Overall visible': passes[passes.overall_visible], 'Clustered': passes[passes.clustered]}
    flow = pd.DataFrame([{'stage':'All detected corners','n':len(df)}]+[{'stage':k,'n':len(v)} for k,v in stages.items()])
    flow['pct_all_detected'] = 100*flow.n/len(df)
    flow.to_csv(DEST/'sample_flow.csv',index = False)

    counts = pd.DataFrame({k:v.delivery_type.value_counts() for k,v in stages.items()}).fillna(0).astype(int)
    pct = counts.div(counts.sum(axis=0),axis=1)*100
    counts.to_csv(DEST/'delivery_counts_by_stage.csv')
    pct.to_csv(DEST/'delivery_percentages_by_stage.csv')


    # Stage-specific retention rates
    retention = pd.DataFrame(index=counts.index)

    retention['total_corners'] = counts['All passes']
    retention['available_frames'] = counts['360 available']
    retention['overall_visible'] = counts['Overall visible']
    retention['clustered'] = counts['Clustered']

    retention['missing_freeze_frame'] = (
        counts['All passes'] - counts['360 available']
    )

    retention['excluded_overall_visibility'] = (
        counts['360 available'] - counts['Overall visible']
    )

    retention['excluded_high_visibility'] = (
        counts['Overall visible'] - counts['Clustered']
    )

    retention['total_excluded'] = (
        counts['All passes'] - counts['Clustered']
    )

    retention['freeze_frame_availability_pct'] = (
        100 * counts['360 available'] / counts['All passes']
    )

    retention['overall_visibility_pass_pct'] = (
        100 * counts['Overall visible'] / counts['360 available']
    )

    retention['high_visibility_pass_pct'] = (
        100 * counts['Clustered'] / counts['Overall visible']
    )

    retention['clustered_given_frame_pct'] = (
        100 * counts['Clustered'] / counts['360 available']
    )

    retention['final_retention_pct'] = (
        100 * counts['Clustered'] / counts['All passes']
    )

    retention['missing_frame_share_of_exclusions_pct'] = (
        100 * retention['missing_freeze_frame']
        / retention['total_excluded'].replace(0, np.nan)
    )

    retention.to_csv(DEST / 'stage_retention_rates.csv')

    # Compare short corners against all other delivery types
    comparison = pd.DataFrame({
        'Short': counts.loc['short'],
        'Other deliveries': counts.drop(index='short').sum()
    }).T

    comparison['freeze_frame_availability_pct'] = (
        100 * comparison['360 available']
        / comparison['All passes']
    )

    comparison['clustered_given_frame_pct'] = (
        100 * comparison['Clustered']
        / comparison['360 available']
    )

    comparison['final_retention_pct'] = (
        100 * comparison['Clustered']
        / comparison['All passes']
    )

    comparison.to_csv(DEST / 'short_vs_other_retention.csv')

    # Visualize conditional retention at each selection stage
    plot_columns = [
        'freeze_frame_availability_pct',
        'overall_visibility_pass_pct',
        'high_visibility_pass_pct'
    ]

    plot_data = retention[plot_columns].rename(columns={
        'freeze_frame_availability_pct': 'Freeze frame available',
        'overall_visibility_pass_pct': 'Overall visibility passed',
        'high_visibility_pass_pct': 'High visibility passed'
    })

    ax = plot_data.plot.bar(
        figsize=(10, 5),
        rot=0,
        width=0.75
    )

    ax.set_ylabel('Conditional retention (%)')
    ax.set_xlabel('Delivery type')
    ax.set_title('Corner retention by selection stage')
    ax.set_ylim(0, 115)
    ax.legend(loc='upper center', ncol=3, fontsize=8)

    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%', fontsize=8, padding=2)

    ax.figure.tight_layout()
    ax.figure.savefig(
        DEST / 'stage_retention_rates.png',
        dpi=200
    )
    plt.close(ax.figure)

    print('\nStage-specific retention rates:')
    print(retention.round(2).to_string())

    print('\nShort vs other delivery types:')
    print(comparison.round(2).to_string())


    table = pd.crosstab(passes.delivery_type, passes.clustered).reindex(columns=[False,True],fill_value=0)
    table.columns = ['excluded', 'included']
    table['total'] = table['excluded'] + table['included']
    table['retention_pct'] = 100 * table.included / table.total
    table['included_mix_pct'] = 100 * table.included / table.included.sum()
    table['excluded_mix_pct'] = 100 * table.excluded / table.excluded.sum()
    table.to_csv(DEST / 'included_vs_excluded.csv')

    chi,p,dof,expected = chi2_contingency(table[['excluded','included']])
    pd.DataFrame([{'chi_square':chi,'p_value':p,'df':dof,'cramers_v':np.sqrt(chi/len(passes)),'min_expected':expected.min(),'n':len(passes)}]).to_csv(DEST / 'selection_association.csv',index=False)
    
    ax = pct.T.plot.bar(stacked = True,figsize = (9,5),rot = 0)
    ax.set_ylabel('Delivery composition (%)'); ax.set_xlabel('Selection stage'); ax.legend(title = 'Delivery type',bbox_to_anchor = (1.02,1),loc = 'upper left')
    ax.figure.tight_layout(); ax.figure.savefig(DEST / 'delivery_composition.png',dpi=200); plt.close(ax.figure)
    print(flow.to_string(index=False)); print(table.round(2).to_string()); print(f'Chi-square p = {p:.6g}, Cramer V = {np.sqrt(chi/len(passes)):.3f}')

if __name__ == '__main__':
    main()
