# Auto-exported from items_workspaces/AG-1140.json -> implementation.python_code
# Calculator AG-1140 | slug ag-02-023--ag-1140 | https://www.supercalculator.top/calc/ag-02-023--ag-1140
# Standard ref: AUTH-AG-FAO56
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    u = units or {}
    ET0_TO_MM_DAY = {'mm/day': 1.0, 'mm/month': 1.0 / 30.4375, 'in/day': 25.4}
    et0 = float(inputs.get('et0', 5.0))
    kc = float(inputs.get('kc', 1.2))
    p_eff = float(inputs.get('p_eff', 3.0))
    f_et0 = ET0_TO_MM_DAY.get(u.get('et0', 'mm/day'), 1.0)
    f_p = ET0_TO_MM_DAY.get(u.get('p_eff', 'mm/day'), 1.0)
    steps = []
    et0_mm_day = et0 * f_et0
    steps.append({'step_no': 1, 'key': 'et0_mm_day', 'formula': 'ET0_norm = ET0 x f_unit', 'substituted': str(et0) + ' x ' + str(f_et0), 'value': et0_mm_day, 'unit': 'mm/day'})
    p_mm_day = p_eff * f_p
    steps.append({'step_no': 2, 'key': 'p_eff_mm_day', 'formula': 'P_eff_norm = P_eff x f_unit', 'substituted': str(p_eff) + ' x ' + str(f_p), 'value': p_mm_day, 'unit': 'mm/day'})
    et_c = kc * et0_mm_day
    steps.append({'step_no': 3, 'key': 'et_c', 'formula': 'ET_c = K_c x ET0', 'substituted': str(kc) + ' x ' + str(et0_mm_day), 'value': et_c, 'unit': 'mm/day'})
    i_net = et_c - p_mm_day
    clamped = False
    if i_net < 0:
        i_net = 0.0
        clamped = True
    steps.append({'step_no': 4, 'key': 'i_net', 'formula': 'I_net = max(ET_c - P_eff, 0)' if clamped else 'I_net = ET_c - P_eff', 'substituted': str(et_c) + ' - ' + str(p_mm_day), 'value': i_net, 'unit': 'mm/day'})
    status = 'safe'
    triggered = -1
    if i_net > 10:
        status = 'critical'
        triggered = 2
    elif i_net > 8:
        status = 'warning'
        triggered = 1
    return {'outputs': {'et_c': et_c, 'i_net': i_net}, 'steps': steps, 'status': status, 'triggered_threshold_index': triggered}

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'et0': 5, 'kc': 1.2, 'p_eff': 3}, {'et0': 'mm/day', 'kc': 'empty', 'p_eff': 'mm/day'}), ensure_ascii=False, indent=2))
