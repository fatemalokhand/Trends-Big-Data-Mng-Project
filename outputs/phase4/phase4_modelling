import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.metrics import log_loss, brier_score_loss, roc_auc_score, roc_curve
show_table = print
pd.set_option('display.max_columns', 60)
pd.set_option('display.width', 200)
pd.set_option('display.max_colwidth', 80)
RANDOM_STATE = 42
BOOTSTRAP_ROUNDS = 2000
REGULARIZATION_VALUES = [0.0001, 0.001, 0.01, 0.1, 1, 10, 100]
TUNING_METHOD = 'grouped_cv'
FINAL_TRAINING_SET = 'train'
LABEL_COLUMN = 'shot'
DATA_FILE = os.path.join('outputs', 'model_dataset.csv')
SETUP_FILE = os.path.join('outputs', 'phase3', 'corner_setup_features.csv')
OUTPUT_DIR = os.path.join('outputs', 'phase4')
os.makedirs(OUTPUT_DIR, exist_ok=True)
plt.rcParams.update({'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#888888', 'axes.grid': True, 'grid.color': '#e5e5e5', 'axes.axisbelow': True, 'font.size': 10})
PLOT_COLORS = {'M0 base rate': '#888888', 'M1': '#2a78d6', 'M2': '#eb6834', 'M2 subset': '#eb6834', 'M4': '#1baf7a'}
dataset = pd.read_csv(DATA_FILE)
data_checks = {'rows = 1,030': len(dataset) == 1030, '336 corners with shot = 1': int(dataset[LABEL_COLUMN].sum()) == 336, 'training shot rate 0.3226': round(dataset.loc[dataset['split'] == 'train', LABEL_COLUMN].mean(), 4) == 0.3226}
for model_name, passed in data_checks.items():
    print(('OK    ' if passed else 'FAIL  ') + model_name)
assert all(data_checks.values()), 'Data does not match Phase 1. Run git pull and check outputs/model_dataset.csv.'

#Step1:summerize the outcome and terminal reason categories, by split. This is a check that the data was processed correctly and that the splits are representative of the overall dataset.
def counts_with_pct(category_column):
    counts = pd.crosstab(dataset[category_column], dataset['split'], margins=True, margins_name='all')[['train', 'validation', 'test', 'all']]
    percentages = (counts / counts.loc['all'] * 100).round(1).add_suffix(' %')
    return pd.concat([counts, percentages], axis=1)
outcome_summary = counts_with_pct('outcome')
ending_summary = counts_with_pct('terminal_reason')
outcome_summary.to_csv(os.path.join(OUTPUT_DIR, 'outcome_categories.csv'))
ending_summary.to_csv(os.path.join(OUTPUT_DIR, 'terminal_reasons.csv'))
print('Outcome of each corner sequence')
show_table(outcome_summary)
print('How each sequence ended')
show_table(ending_summary)
print('Check: only no_shot has shot = 0')
show_table(pd.crosstab(dataset['outcome'], dataset[LABEL_COLUMN]))

#Step2: Prep features for logistic regression. Categorical features are one-hot encoded, with a reference level dropped to avoid collinearity. Numeric features are standardized to mean 0 and standard deviation 1. The reference levels for categorical features are chosen to be the most common category in the training data, so that odds ratios above 1 indicate higher odds than the typical corner.
MODEL_FEATURES = {'M1': {'cat': ['corner_side', 'delivery_type', 'pass_height', 'body_part'], 'num': []}, 'M2': {'cat': ['corner_side', 'delivery_type', 'pass_height', 'body_part'], 'num': ['end_x', 'end_y_m', 'pass_length', 'pass_angle_m']}}
# Odds ratios use these categories as their comparison points.
REFERENCE_LEVELS = {'corner_side': 'left', 'delivery_type': 'inswinging', 'pass_height': 'High Pass', 'body_part': 'Right Foot'}
# Exclude outcomes, post-kick details, identifiers, and split labels from predictors.
EXCLUDED_COLUMNS = {'outcome', 'terminal_reason', 'shot', 'goal', 'sequence_action_count', 'elapsed_seconds', 'first_contact', 'delivery_outcome', 'delivery_completed', 'led_to_shot_assist', 'corner_id', 'match_id', 'event_id', 'corner_timestamp', 'match_date', 'split', 'split_competition'}
for model_name, feature_spec in MODEL_FEATURES.items():
    input_columns = feature_spec['cat'] + feature_spec['num']
    assert not set(input_columns) & EXCLUDED_COLUMNS, f'{model_name} uses a forbidden column'
    assert not dataset[input_columns].isna().any().any(), f'{model_name} has missing values'
print('Leakage and missing-value checks passed')

def build_classifier(feature_spec, regularization):
    transformers = [('cat', OneHotEncoder(drop=[REFERENCE_LEVELS[c] for c in feature_spec['cat']], handle_unknown='ignore', sparse_output=False), feature_spec['cat'])]
    if feature_spec['num']:
        transformers.append(('num', StandardScaler(), feature_spec['num']))
    return Pipeline([('prep', ColumnTransformer(transformers)), ('model', LogisticRegression(C=regularization, max_iter=5000))])

def shot_probabilities(classifier, frame):
    return classifier.predict_proba(frame)[:, 1]

#Step3: Train and select prediction models
training_data = dataset[dataset['split'] == 'train'].reset_index(drop=True)
validation_data = dataset[dataset['split'] == 'validation'].reset_index(drop=True)
test_data = dataset[dataset['split'] == 'test'].reset_index(drop=True)
training_rate = training_data[LABEL_COLUMN].mean()
# a) Tune C with grouped cross-validation on the training split.
cv_splits = list(GroupKFold(n_splits=5).split(training_data, training_data[LABEL_COLUMN], groups=training_data['match_id']))

def mean_cv_loss(feature_spec, regularization):
    fold_losses = []
    for fit_indices, score_indices in cv_splits:
        fit_frame, score_frame = (training_data.iloc[fit_indices], training_data.iloc[score_indices])
        fold_losses.append(log_loss(score_frame[LABEL_COLUMN], shot_probabilities(build_classifier(feature_spec, regularization).fit(fit_frame, fit_frame[LABEL_COLUMN]), score_frame), labels=[0, 1]))
    return np.mean(fold_losses)
cv_baseline_loss = np.mean([log_loss(training_data.iloc[score_frame][LABEL_COLUMN], np.full(len(score_frame), training_data.iloc[fit_frame][LABEL_COLUMN].mean()), labels=[0, 1]) for fit_frame, score_frame in cv_splits])
cv_search_table = pd.DataFrame([{'model': n, 'C': regularization, 'cv_log_loss': mean_cv_loss(feature_spec, regularization)} for n, feature_spec in MODEL_FEATURES.items() for regularization in REGULARIZATION_VALUES])
cv_best_values = cv_search_table.loc[cv_search_table.groupby('model')['cv_log_loss'].idxmin()].set_index('model')['C'].to_dict()
print(f'Grouped 5-fold CV log loss (base rate scores {cv_baseline_loss:.4f})')
show_table(cv_search_table.pivot(index='C', columns='model', values='cv_log_loss').round(4))
# b) Run the same search on the validation split for comparison.
validation_search_table = pd.DataFrame([{'model': n, 'C': regularization, 'validation_log_loss': log_loss(validation_data[LABEL_COLUMN], shot_probabilities(build_classifier(feature_spec, regularization).fit(training_data, training_data[LABEL_COLUMN]), validation_data))} for n, feature_spec in MODEL_FEATURES.items() for regularization in REGULARIZATION_VALUES])
validation_best_values = validation_search_table.loc[validation_search_table.groupby('model')['validation_log_loss'].idxmin()].set_index('model')['C'].to_dict()
print(f'Validation log loss (base rate scores {log_loss(validation_data[LABEL_COLUMN], np.full(len(validation_data), training_rate)):.4f})')
show_table(validation_search_table.pivot(index='C', columns='model', values='validation_log_loss').round(4))
selected_values = cv_best_values if TUNING_METHOD == 'grouped_cv' else validation_best_values
print('C chosen by grouped CV:', cv_best_values)
print('C chosen on validation:', validation_best_values)
print(f"Using TUNE_ON = '{TUNING_METHOD}':", selected_values)
cv_search_table.to_csv(os.path.join(OUTPUT_DIR, 'tuning_grouped_cv.csv'), index=False)
validation_search_table.to_csv(os.path.join(OUTPUT_DIR, 'tuning_validation.csv'), index=False)
# c) Lock in the selected settings and fit the final models before evaluating test.
final_training_data = training_data if FINAL_TRAINING_SET == 'train' else pd.concat([training_data, validation_data], ignore_index=True)
trained_models = {n: build_classifier(feature_spec, selected_values[n]).fit(final_training_data, final_training_data[LABEL_COLUMN]) for n, feature_spec in MODEL_FEATURES.items()}
final_training_rate = final_training_data[LABEL_COLUMN].mean()
run_settings = {'tuned on': TUNING_METHOD, 'C per model': selected_values, 'final fit on': FINAL_TRAINING_SET, 'bootstrap': f'{BOOTSTRAP_ROUNDS} resamples by match, seed {RANDOM_STATE}'}
pd.Series(run_settings).to_csv(os.path.join(OUTPUT_DIR, 'final_choices.csv'), header=False)
for setting, setting_value in run_settings.items():
    print(f'{setting:>14}: {setting_value}')

# (d) Inspect the fitted coefficients as odds ratios.

def extract_odds_ratios(classifier):
    names = classifier.named_steps['prep'].get_feature_names_out()
    coefficients = classifier.named_steps['model'].coef_[0]
    counts = pd.DataFrame({'feature': [n.split('__', 1)[1] for n in names], 'coefficient': coefficients})
    counts['odds_ratio'] = np.exp(counts['coefficient'])
    return counts.sort_values('odds_ratio', ascending=False).round(3).reset_index(drop=True)
final_odds_table = extract_odds_ratios(trained_models['M2'])
interpretation_odds_table = extract_odds_ratios(build_classifier(MODEL_FEATURES['M2'], 1.0).fit(final_training_data, final_training_data[LABEL_COLUMN]))
final_odds_table.to_csv(os.path.join(OUTPUT_DIR, 'odds_ratios_M2.csv'), index=False)
interpretation_odds_table.to_csv(os.path.join(OUTPUT_DIR, 'odds_ratios_M2_C1_interpretation.csv'), index=False)
print('Reference categories:', REFERENCE_LEVELS)
print('Final M2 (regularised):')
show_table(final_odds_table)
print('M2 with C = 1, for interpretation only:')
show_table(interpretation_odds_table)
print('1 standard deviation of each numeric feature:')
show_table(final_training_data[MODEL_FEATURES['M2']['num']].std().round(2).to_frame('1 SD'))

#Step4: Compare against the =base rate model
def calculate_metrics(actual_values, probabilities):
    return {'log_loss': log_loss(actual_values, probabilities, labels=[0, 1]), 'brier': brier_score_loss(actual_values, probabilities), 'roc_auc': roc_auc_score(actual_values, probabilities) if len(np.unique(actual_values)) == 2 else np.nan}

def match_bootstrap(frame, prediction_sets, comparisons=(), rounds=BOOTSTRAP_ROUNDS, random_state=RANDOM_STATE):
    rng = np.random.default_rng(random_state)
    actual_values = frame[LABEL_COLUMN].to_numpy()
    match_rows = {m: np.flatnonzero(frame['match_id'].to_numpy() == m) for m in frame['match_id'].unique()}
    match_ids = list(match_rows)
    observed_metrics = {n: calculate_metrics(actual_values, probabilities) for n, probabilities in prediction_sets.items()}
    bootstrap_metrics = {n: [] for n in prediction_sets}
    bootstrap_differences = {comparison: [] for comparison in comparisons}
    for _ in range(rounds):
        idx = np.concatenate([match_rows[match_ids[i]] for i in rng.choice(len(match_ids), len(match_ids), replace=True)])
        if len(np.unique(actual_values[idx])) < 2:
            continue
        m = {n: calculate_metrics(actual_values[idx], probabilities[idx]) for n, probabilities in prediction_sets.items()}
        for n in prediction_sets:
            bootstrap_metrics[n].append(m[n])
        for left_model, right_model in comparisons:
            bootstrap_differences[left_model, right_model].append({setting: m[left_model][setting] - m[right_model][setting] for setting in m[left_model]})

    def summarize_interval(observed, samples):
        sample_table = pd.DataFrame(samples)
        return {**observed, **{f'{setting}_lo': sample_table[setting].quantile(0.025) for setting in observed}, **{f'{setting}_hi': sample_table[setting].quantile(0.975) for setting in observed}}
    metric_order = ['log_loss', 'log_loss_lo', 'log_loss_hi', 'brier', 'brier_lo', 'brier_hi', 'roc_auc', 'roc_auc_lo', 'roc_auc_hi']
    result_table = pd.DataFrame({n: summarize_interval(observed_metrics[n], bootstrap_metrics[n]) for n in prediction_sets}).T[metric_order].astype(float).round(4)
    difference_table = pd.DataFrame({f'{left_model} - {right_model}': summarize_interval({setting: observed_metrics[left_model][setting] - observed_metrics[right_model][setting] for setting in observed_metrics[left_model]}, bootstrap_differences[left_model, right_model]) for left_model, right_model in comparisons}).T
    return (result_table, difference_table[metric_order].astype(float).round(4) if comparisons else difference_table)

def classify_comparisons(bootstrap_differences):
    decisions = {}
    for model_name, comparison_row in bootstrap_differences.iterrows():
        if comparison_row['log_loss_hi'] < 0 and comparison_row['brier_hi'] < 0:
            decisions[model_name] = 'clearly better (both intervals below 0)'
        elif comparison_row['log_loss_lo'] > 0 or comparison_row['brier_lo'] > 0:
            decisions[model_name] = 'clearly worse'
        elif comparison_row['log_loss'] < 0 and comparison_row['brier'] < 0:
            decisions[model_name] = 'better on average, but intervals include 0 (not statistically clear)'
        else:
            decisions[model_name] = 'no improvement'
    return pd.Series(decisions, name='verdict').to_frame()
test_predictions = {'M0 base rate': np.full(len(test_data), final_training_rate)}
test_predictions.update({n: shot_probabilities(m, test_data) for n, m in trained_models.items()})
test_metric_table, test_difference_table = match_bootstrap(test_data, test_predictions, [('M1', 'M0 base rate'), ('M2', 'M0 base rate'), ('M2', 'M1')])
test_metric_table.to_csv(os.path.join(OUTPUT_DIR, 'test_results.csv'))
test_difference_table.to_csv(os.path.join(OUTPUT_DIR, 'test_differences.csv'))
print(f"Test split: {len(test_data)} corners, {test_data['match_id'].nunique()} matches, shot rate {test_data[LABEL_COLUMN].mean():.3f}")
print(f"M0 on test: log loss {test_metric_table.loc['M0 base rate', 'log_loss']:.3f}, Brier {test_metric_table.loc['M0 base rate', 'brier']:.3f}")
show_table(test_difference_table.loc[['M1 - M0 base rate', 'M2 - M0 base rate']])
show_table(classify_comparisons(test_difference_table.loc[['M1 - M0 base rate', 'M2 - M0 base rate']]))

#step5: Split data by match to prevent data leakage
matches_by_split = {split_name: set(dataset.loc[dataset['split'] == split_name, 'match_id']) for split_name in ['train', 'validation', 'test']}
split_overlap_counts = {f'{left_model} & {right_model}': len(matches_by_split[left_model] & matches_by_split[right_model]) for left_model, right_model in [('train', 'validation'), ('train', 'test'), ('validation', 'test')]}
print('Matches shared between splits (must all be 0):', split_overlap_counts)
assert all((setting_value == 0 for setting_value in split_overlap_counts.values())), 'A match appears in more than one split'
for fit_indices, score_indices in cv_splits:
    assert not set(training_data.iloc[fit_indices]['match_id']) & set(training_data.iloc[score_indices]['match_id'])
print('Cross-validation folds also keep matches separate')
show_table(dataset.groupby('split').agg(corners=(LABEL_COLUMN, 'size'), matches=('match_id', 'nunique'), shot_rate=(LABEL_COLUMN, 'mean')).round(3))

#step6: Evaluate using log loss, Brier score, and ROC AUC. Log loss and Brier score are proper scoring rules that reward accurate probability estimates. ROC AUC measures the ability to rank corners by their likelihood of resulting in a shot, but does not evaluate the quality of the probability estimates themselves.
print('Each model on the test split (point value, then 95% interval):')
show_table(test_metric_table)

def save_calibration_plot(actual_values, prediction_sets, chart_title, image_filename, number_of_bins=5):
    # Save the figure rather than opening a window, then close it to free resources.
    figure, (calibration_axis, histogram_axis) = plt.subplots(2, 1, figsize=(6.5, 7), height_ratios=[3, 1], sharex=True)
    plot_limit = max(0.6, max((np.max(probabilities) for probabilities in prediction_sets.values())) + 0.05)
    calibration_axis.plot([0, plot_limit], [0, plot_limit], ls='--', color='#aaaaaa', lw=1, label='Perfect calibration')
    for model_name, probabilities in prediction_sets.items():
        if model_name.startswith('M0'):
            calibration_axis.axhline(np.mean(actual_values), color=PLOT_COLORS[model_name], lw=1, ls=':', label=f'Observed shot rate ({np.mean(actual_values):.2f})')
            continue
        probability_bins = pd.qcut(pd.Series(probabilities).rank(method='first'), number_of_bins, labels=False)
        binned_data = pd.DataFrame({'y': np.asarray(actual_values), 'p': probabilities, 'bin': probability_bins}).groupby('bin')
        calibration_axis.plot(binned_data['p'].mean(), binned_data['y'].mean(), marker='o', ms=7, lw=2, color=PLOT_COLORS[model_name], label=model_name)
        histogram_axis.hist(probabilities, bins=24, range=(0, plot_limit), histtype='step', lw=2, color=PLOT_COLORS[model_name])
    calibration_axis.set_xlim(0, plot_limit)
    calibration_axis.set_ylim(0, plot_limit)
    calibration_axis.set_ylabel('Observed shot rate')
    calibration_axis.set_title(chart_title)
    calibration_axis.legend(frameon=False, fontsize=9, loc='upper left')
    histogram_axis.set_xlabel('Predicted probability of a shot')
    histogram_axis.set_ylabel('Corners')
    plt.tight_layout()
    figure.savefig(os.path.join(OUTPUT_DIR, image_filename), dpi=150)
    plt.close(figure)
save_calibration_plot(test_data[LABEL_COLUMN], test_predictions, 'Calibration on the test split', 'calibration_test.png')

def save_metric_comparison(metrics_table):
    # Plot each test metric with its match-bootstrap 95% confidence interval.
    metric_specs = [
        ('log_loss', 'Log loss', 'Lower is better'),
        ('brier', 'Brier score', 'Lower is better'),
        ('roc_auc', 'ROC-AUC', 'Higher is better')
    ]
    model_names = metrics_table.index.tolist()
    figure, axes = plt.subplots(1, 3, figsize=(13, 4))
    for axis, (metric_name, title, direction) in zip(axes, metric_specs):
        values = metrics_table[metric_name].to_numpy(dtype=float)
        lower = metrics_table[f'{metric_name}_lo'].to_numpy(dtype=float)
        upper = metrics_table[f'{metric_name}_hi'].to_numpy(dtype=float)
        errors = np.vstack([values - lower, upper - values])
        positions = np.arange(len(model_names))
        axis.bar(positions, values, color=[PLOT_COLORS.get(name, '#888888') for name in model_names], alpha=0.85)
        axis.errorbar(positions, values, yerr=errors, fmt='none', ecolor='#333333', capsize=4, linewidth=1)
        axis.set_xticks(positions, model_names, rotation=25, ha='right')
        axis.set_title(title)
        axis.set_ylabel('Score')
        axis.text(0.02, 0.97, direction, transform=axis.transAxes, va='top', fontsize=8, color='#555555')
    figure.suptitle('Test-set model metrics with 95% match-bootstrap intervals')
    figure.tight_layout()
    figure.savefig(os.path.join(OUTPUT_DIR, 'test_metric_comparison.png'), dpi=150)
    plt.close(figure)

def save_roc_plot(actual_values, prediction_sets):
    # Show how well each learned model separates shot and no-shot sequences.
    figure, axis = plt.subplots(figsize=(6.5, 6))
    axis.plot([0, 1], [0, 1], linestyle='--', color='#aaaaaa', label='Chance level')
    if len(np.unique(actual_values)) == 2:
        for model_name, probabilities in prediction_sets.items():
            if model_name.startswith('M0'):
                continue
            false_positive_rate, true_positive_rate, _ = roc_curve(actual_values, probabilities)
            area = roc_auc_score(actual_values, probabilities)
            axis.plot(false_positive_rate, true_positive_rate, lw=2, color=PLOT_COLORS[model_name], label=f'{model_name} (AUC = {area:.3f})')
        axis.set_xlabel('False positive rate')
        axis.set_ylabel('True positive rate')
        axis.set_title('ROC curves on the test split')
        axis.legend(frameon=False, loc='lower right')
    else:
        axis.text(0.5, 0.5, 'ROC curve unavailable: test split contains only one outcome class', ha='center', va='center', wrap=True)
        axis.set_title('ROC curves on the test split')
    axis.set_xlim(0, 1)
    axis.set_ylim(0, 1.02)
    figure.tight_layout()
    figure.savefig(os.path.join(OUTPUT_DIR, 'roc_curve_test.png'), dpi=150)
    plt.close(figure)

save_metric_comparison(test_metric_table)
save_roc_plot(test_data[LABEL_COLUMN], test_predictions)

#step7: compare models with and without destination, length, and angle features. This is a check that the model is not overfitting to the training data.
show_table(test_difference_table.loc[['M2 - M1']])
show_table(classify_comparisons(test_difference_table.loc[['M2 - M1']]))

#Step8: test whether 360-degree setup features improve prediction
SETUP_FEATURE_COLUMNS = ['attackers_z1', 'attackers_z2', 'attackers_z4', 'attackers_z5', 'defenders_z1', 'defenders_z2', 'defenders_z4', 'defenders_z5']
VISIBILITY_COLUMNS = ['coverage_z1', 'coverage_z2', 'coverage_z4', 'coverage_z5']
setup_data = pd.read_csv(SETUP_FILE)
visible_setup_rows = setup_data[setup_data[VISIBILITY_COLUMNS].ge(0.95 - 1e-09).all(axis=1)]
setup_dataset = dataset.merge(visible_setup_rows[['corner_id'] + SETUP_FEATURE_COLUMNS], on='corner_id', how='inner')
assert len(setup_dataset) == len(visible_setup_rows), 'Some corner_ids did not match between the two files'
print(f"Eligible corners (>= 95% visible): {len(setup_dataset)} in {setup_dataset['match_id'].nunique()} matches")
show_table(setup_dataset.groupby('split').agg(corners=(LABEL_COLUMN, 'size'), matches=('match_id', 'nunique'), shot_rate=(LABEL_COLUMN, 'mean')).round(3))
SETUP_MODELS = {'M2 subset': MODEL_FEATURES['M2'], 'M4': {'cat': MODEL_FEATURES['M2']['cat'], 'num': MODEL_FEATURES['M2']['num'] + SETUP_FEATURE_COLUMNS}}
SETUP_REGULARIZATION = selected_values['M2']
setup_comparisons = [('M4', 'M2 subset'), ('M4', 'M0 base rate'), ('M2 subset', 'M0 base rate')]
setup_training_data = setup_dataset[setup_dataset['split'] == 'train'] if FINAL_TRAINING_SET == 'train' else setup_dataset[setup_dataset['split'].isin(['train', 'validation'])]
setup_test_data = setup_dataset[setup_dataset['split'] == 'test'].reset_index(drop=True)
# a) Evaluate on the held-out test corners with sufficient 360 coverage.
setup_test_predictions = {'M0 base rate': np.full(len(setup_test_data), setup_training_data[LABEL_COLUMN].mean())}
setup_test_predictions.update({n: shot_probabilities(build_classifier(feature_spec, SETUP_REGULARIZATION).fit(setup_training_data, setup_training_data[LABEL_COLUMN]), setup_test_data) for n, feature_spec in SETUP_MODELS.items()})
setup_test_metrics, setup_test_differences = match_bootstrap(setup_test_data, setup_test_predictions, setup_comparisons)
print(f"\n(1) Test split: {len(setup_test_data)} corners in {setup_test_data['match_id'].nunique()} matches")
show_table(setup_test_metrics)
show_table(setup_test_differences)
show_table(classify_comparisons(setup_test_differences))
# b) Generate grouped out-of-fold predictions for every eligible corner.
out_of_fold_predictions = {n: np.zeros(len(setup_dataset)) for n in ['M0 base rate', 'M2 subset', 'M4']}
for fit_indices, te_idx in GroupKFold(n_splits=5).split(setup_dataset, setup_dataset[LABEL_COLUMN], groups=setup_dataset['match_id']):
    fit_frame, te = (setup_dataset.iloc[fit_indices], setup_dataset.iloc[te_idx])
    out_of_fold_predictions['M0 base rate'][te_idx] = fit_frame[LABEL_COLUMN].mean()
    for n, feature_spec in SETUP_MODELS.items():
        out_of_fold_predictions[n][te_idx] = shot_probabilities(build_classifier(feature_spec, SETUP_REGULARIZATION).fit(fit_frame, fit_frame[LABEL_COLUMN]), te)
setup_cv_metrics, setup_cv_differences = match_bootstrap(setup_dataset, out_of_fold_predictions, setup_comparisons)
print(f"\n(2) Grouped 5-fold CV: {len(setup_dataset)} corners in {setup_dataset['match_id'].nunique()} matches")
show_table(setup_cv_metrics)
show_table(setup_cv_differences)
show_table(classify_comparisons(setup_cv_differences))
save_calibration_plot(setup_dataset[LABEL_COLUMN], out_of_fold_predictions, 'Calibration, 360 subset (grouped CV)', 'calibration_setup_cv.png')
setup_test_metrics.to_csv(os.path.join(OUTPUT_DIR, 'setup_test_results.csv'))
setup_test_differences.to_csv(os.path.join(OUTPUT_DIR, 'setup_test_differences.csv'))
setup_cv_metrics.to_csv(os.path.join(OUTPUT_DIR, 'setup_cv_results.csv'))
setup_cv_differences.to_csv(os.path.join(OUTPUT_DIR, 'setup_cv_differences.csv'))

#step 9: evaluate transfer to later matches and a held out competition. This is a check that the model is not overfitting to the training data.
HOLDOUT_SCHEMES = {'Group stage -> knockouts': (dataset['competition_stage'] == 'Group Stage', dataset['competition_stage'] != 'Group Stage'), 'Euro 2020 -> World Cup 2022': (dataset['split_competition'] == 'train_holdout', dataset['split_competition'] == 'test_holdout')}
holdout_results = []
for evaluation_name, (training_mask, testing_mask) in HOLDOUT_SCHEMES.items():
    fit_frame, te = (dataset[training_mask].reset_index(drop=True), dataset[testing_mask].reset_index(drop=True))
    prediction_sets = {'M0 base rate': np.full(len(te), fit_frame[LABEL_COLUMN].mean())}
    prediction_sets.update({n: shot_probabilities(build_classifier(feature_spec, selected_values[n]).fit(fit_frame, fit_frame[LABEL_COLUMN]), te) for n, feature_spec in MODEL_FEATURES.items()})
    result_table, difference_table = match_bootstrap(te, prediction_sets, [('M1', 'M0 base rate'), ('M2', 'M0 base rate'), ('M2', 'M1')])
    print(f"\n{evaluation_name}: train {len(fit_frame)} corners (shot rate {fit_frame[LABEL_COLUMN].mean():.3f}), test {len(te)} corners in {te['match_id'].nunique()} matches (shot rate {te[LABEL_COLUMN].mean():.3f})")
    show_table(result_table)
    show_table(difference_table)
    show_table(classify_comparisons(difference_table))
    save_calibration_plot(te[LABEL_COLUMN], prediction_sets, f'Calibration: {evaluation_name}', 'calibration_' + evaluation_name.split(' ->')[0].lower().replace(' ', '_') + '_holdout.png')
    holdout_results += [result_table.assign(scheme=evaluation_name), difference_table.assign(scheme=evaluation_name)]
pd.concat(holdout_results).to_csv(os.path.join(OUTPUT_DIR, 'holdout_results.csv'))

#step 10: combine the model comparison verdicts 
comparison_summary = pd.concat([classify_comparisons(test_difference_table).assign(evaluation='Random test split'), classify_comparisons(setup_cv_differences).assign(evaluation='360 subset, grouped CV'), classify_comparisons(setup_test_differences).assign(evaluation='360 subset, test split')] + [classify_comparisons(counts.drop(columns='scheme')).assign(evaluation=counts['scheme'].iloc[0]) for counts in holdout_results[1::2]]).rename_axis('comparison').reset_index()[['evaluation', 'comparison', 'verdict']]
comparison_summary.to_csv(os.path.join(OUTPUT_DIR, 'summary.csv'), index=False)
show_table(comparison_summary)
print('All outputs saved to', OUTPUT_DIR)
