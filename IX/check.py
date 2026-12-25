# SPDX-License-Identifier: GPL-3.0-or-later
"""Audit the published trial tables. No geometry, network, or third-party packages needed."""
from pathlib import Path
import csv
import math
from statistics import median

HERE = Path(__file__).resolve().parent / 'data'


def load(name):
    with (HERE / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def require(flag, reason):
    if not flag:
        raise ValueError(reason)


def match(a, b, label, tolerance=0.000002):
    require(math.isclose(float(a), float(b), abs_tol=tolerance, rel_tol=0), f'{label}: {a} vs {b}')


def keyed(rows, *keys):
    result = {tuple(r[k] for k in keys): r for r in rows}
    require(len(rows) == len(result), 'Duplicate observation')
    return result


def main():
    rounds = keyed(load('rounds'), 'plan', 'step')
    horns = keyed(load('horns'), 'plan', 'step', 'side')
    trials = keyed(load('trials'), 'plan', 'step')
    plan_sizes = {'P01': 3, 'P02': 3, 'P03': 2, 'P04': 2, 'P05': 2,
                  'P06': 2, 'P07': 2, 'P08': 3, 'P09': 3}
    require(len(trials) == sum(plan_sizes.values()), 'Trial count')
    check_keys = {('base', '0')} | {(p, str(j)) for p in ('P01', 'P02') for j in (1, 2, 3)}
    require(set(rounds) == check_keys and len(horns) == 2 * len(rounds), 'Stage count')
    original = float(rounds['base', '0']['total_mm'])
    require(original > 0, 'Missing initial length')
    for (plan, step), row in rounds.items():
        total = 0.0
        for side, field in [('L', 'left_mm'), ('R', 'right_mm')]:
            horn = horns[plan, step, side]
            match(horn['remeasured_mm'], horn['tool_mm'], 'Two recorded measurements')
            match(horn['tool_mm'], row[field], 'Per-horn length')
            match(horn['lock_motion_mm'], 0, 'Locked-point motion', 0)
            require(int(horn['faces']) == int(row['faces_each']) == 2084 * 4**int(step), 'Face count')
            total += float(horn['remeasured_mm'])
        match(total, row['total_mm'], 'Sum of both horns')
        match(100 * (1 - total / original), row['decrease_pct'], 'Reduction')
        require(row['locks_each'] == '174', 'Lock count')
        if plan == 'P01':
            match(original, total, 'Midpoint control')
        if plan != 'base':
            for col in ('total_mm', 'decrease_pct', 'travel_mm', 'locks_each', 'faces_each'):
                match(row[col], trials[plan, step][col], col)
    for plan, size in plan_sizes.items():
        for j in range(1, size + 1):
            row = trials[plan, str(j)]
            require(int(row['depth_steps']) == size and int(row['faces_each']) == 2084 * 4**j, plan)
            match(100 * (1 - float(row['total_mm']) / original), row['decrease_pct'], plan)
            require(0 <= float(row['travel_mm']) <= float(row['budget_mm']) + 1e-8, 'Travel cap')
            if plan == 'P02':
                ctrl = trials['P01', str(j)]
                for col in ('locks_each', 'reach_mm', 'depth_mm', 'threshold_deg', 'shoulder_weight'):
                    match(ctrl[col], row[col], 'Matched control')
                match(ctrl['budget_mm'], 0, 'Control budget')
                match(row['budget_mm'], 0.278, 'Trial budget')
    projection = keyed(load('projection'), 'frame')
    require(len(projection) == 20, 'Projection count')
    require(all((p['width_px'], p['height_px'], p['sample_deg']) == ('2160', '3840', '0.5')
                for p in projection.values()), 'Projection setup')
    maxima = [max(float(row[side + '_px']) for row in projection.values()) for side in ('left','right')]
    times = keyed(load('times'), 'pair', 'steps')
    require(len(times) == 14, 'Timing count')
    for row in times.values():
        match(float(row['left_s']) + float(row['right_s']), row['total_s'], 'Serial wall time')
    med = [median(float(times[str(i), n]['total_s']) for i in range(1, 8)) for n in ('2','3')]
    r2, r3 = rounds['P02', '2'], rounds['P02', '3']
    second, third = (float(r['total_mm']) for r in (r2, r3))
    result = [original, second, third, original-third, 100*(1-third/original),
              100*(second-third)/original, *med, *maxima]
    require([round(x, 2) for x in result] == [3720.32,804.06,734.31,2986.01,80.26,1.87,
                                              1.98,8.83,1.37,1.09], 'Published rounded values')
    print('Both horns (mm): %.2f -> %.2f -> %.2f (base, pass 2, pass 3)' % tuple(result[:3]))
    print('Change: %.2f mm / %.2f%%, last pass adds %.2f percentage points' % tuple(result[3:6]))
    print('CLI medians: %.2f and %.2f s. Maximum sampled offsets: L %.2f, R %.2f px.' % tuple(result[6:]))
    print('OK: nine settings on one pair of horns. Tables only. No geometry or rendering rerun.')


if __name__ == '__main__':
    main()
