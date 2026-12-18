"""
    python main.py              run every phase in order
    python main.py --phase 4    run one phase only
    python main.py --from 3     run Phase 3 and everything after it
    python main.py --list       show the steps without running them

"""

import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REQUIRED_DATA = [
    'data/euro_2020/events',
    'data/euro_2020/three-sixty',
    'data/world_cup_2022/events',
    'data/world_cup_2022/three-sixty',
    'data/premier_league_2015_2016/events',
]

# (script, extra arguments, what it does)
PHASES = {
    1: ('Phase 1: corner extraction, audit and baseline', [
        ('check_data.py', [], 'check every match has event and 360 files'),
        ('extract_corners.py', [], 'extract corners and their sequences, label shot / goal'),
        ('audit_corners.py', [], 'compare extraction with the 100-corner manual audit'),
        ('audit_fresh.py', ['score'], 'score the fresh 50-corner audit (two reviewers)'),
        ('extract_delivery_features.py', [], 'delivery features for every corner'),
        ('validate_delivery_features.py', [], 'check delivery features against the sequences'),
        ('verify_completed_corners.py', [], 'spot-check completed deliveries against raw events'),
        ('baseline.py', [], 'match split 70/15/15, leakage check, base-rate baselines'),
        ('three_sixty.py', [], '360 freeze-frame availability and visibility filter'),
    ]),

    2: ('Phase 2: descriptive and team analysis', [
        ('descriptives.py', [], 'shot rates with n and 95% CIs, team corner counts'),
        ('team_analysis.py', [], 'team delivery and outcome rates with shrinkage'),
        ('international_team_tournament_analysis.py', [], 'delivery and target zone by team and tournament'),
        ('extract_premier_league_corners.py', [], 'extract Premier League 2015/16 corners'),
        ('audit_pl.py', ['score'], 'score the blind Premier League audit'),
        ('outswing_inswing_regression.py', [], 'outswinging vs inswinging logistic regression'),
        ('premier_league_outswing_regression.py', [], 'Premier League outswinging vs inswinging regression'),
        ('premier_league_regression_robustness.py', [], 'Premier League regression robustness checks'),
        ('premier_league_team_analysis.py', [], 'Premier League team analysis (full season)'),
        ('visualizations.py', [], 'descriptive figures and end-location heatmap'),
    ]),

    3: ('Phase 3: 360 setups, spatial continuum and outcomes', [
        ('extract_360_positions.py', [], 'player positions from 360 freeze frames'),
        ('setup_features.py', [], 'attacker / defender counts and coverage per zone'),
        ('cluster_setups.py', [], 'descriptive partition of corner setups'),
        ('cluster_stability.py', [], 'cluster stability checks'),
        ('visualize_clusters.py', [], 'spatial setup figures'),
        ('cluster_outcomes.py', [], 'shot / goal rates by cluster'),
        ('analyze_setup_continuum.py', [], 'standardized PCA, median split and continuous shot regression'),
        ('full_box_outcomes.py', [], 'sensitivity: full-box clustering'),
        ('analyze_360_selection.py', [], 'freeze-frame availability and visibility selection bias'),
        ('analyze_corner_routines.py', [], 'combined setup and delivery routines'),
        ('interpret_cluster_effect.py', [], 'size and uncertainty of the cluster effect'),
    ]),

    4: ('Phase 4: outcome prediction', [
        ('phase4_modelling.py', [], 'repeated grouped CV, 360 comparison, holdouts, calibration'),
    ]),

    5: ('Phase 5: team tournament profiles', [
        ('generate_team_dossiers.py', [], 'team tables for Spain, Argentina and France'),
        ('visualize_team_dossiers.py', [], 'tournament profile figures and PDFs'),
    ]),
}


def check_data():
    missing = [p for p in REQUIRED_DATA if not (ROOT / p).exists()]
    if missing:
        print('Missing data folders:')
        for p in missing:
            print('   ', p)
        print('Download them first:  python download_data.py   and   python download_premier_league.py')
        sys.exit(1)


def run_step(script, args, description):
    print(f'\n--- {script} {" ".join(args)}  ({description})', flush=True)
    start = time.time()
    env = {**os.environ, 'MPLBACKEND': 'Agg', 'PYTHONIOENCODING': 'utf-8'}  # no plot windows
    result = subprocess.run([sys.executable, script, *args], cwd=ROOT, env=env)
    if result.returncode != 0:
        print(f'\nFAILED: {script} (exit code {result.returncode}). Fix it, then rerun from here with:')
        print(f'    python main.py --from {current_phase}')
        sys.exit(result.returncode)
    print(f'--- done in {time.time() - start:.0f} s')


def main():
    global current_phase
    parser = argparse.ArgumentParser(description='Run the P6-a pipeline.')
    parser.add_argument('--phase', type=int, choices=PHASES, help='run only this phase')
    parser.add_argument('--from', dest='start', type=int, choices=PHASES, default=1,
                        help='run this phase and every phase after it')
    parser.add_argument('--list', action='store_true', help='list the steps and exit')
    options = parser.parse_args()

    phases = [options.phase] if options.phase else [p for p in PHASES if p >= options.start]

    if options.list:
        for p in phases:
            title, steps = PHASES[p]
            print(title)
            for script, args, description in steps:
                print(f'    {script} {" ".join(args)}'.ljust(52), description)
        return

    check_data()
    start = time.time()
    for current_phase in phases:
        title, steps = PHASES[current_phase]
        print('\n' + '=' * 70 + f'\n{title}\n' + '=' * 70)
        for script, args, description in steps:
            run_step(script, args, description)
    print(f'\nAll done in {(time.time() - start) / 60:.1f} min. Results are in outputs/.')


current_phase = 1

if __name__ == '__main__':
    main()