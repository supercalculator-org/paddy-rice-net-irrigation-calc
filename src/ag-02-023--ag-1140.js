/* eslint-disable */
// Auto-exported from items_workspaces/AG-1140.json -> implementation.js_code
// Calculator AG-1140 | slug ag-02-023--ag-1140 | https://www.supercalculator.top/calc/ag-02-023--ag-1140
// Standard ref: AUTH-AG-FAO56
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const u = units || {};
  const ET0_TO_MM_DAY = { 'mm/day': 1.0, 'mm/month': 1.0 / 30.4375, 'in/day': 25.4 };
  const et0 = Number(inputs.et0);
  const kc = Number(inputs.kc);
  const pEff = Number(inputs.p_eff);
  const fEt0 = ET0_TO_MM_DAY[u.et0] !== undefined ? ET0_TO_MM_DAY[u.et0] : 1.0;
  const fP = ET0_TO_MM_DAY[u.p_eff] !== undefined ? ET0_TO_MM_DAY[u.p_eff] : 1.0;
  const steps = [];
  const et0MmDay = et0 * fEt0;
  steps.push({ step_no: 1, key: 'et0_mm_day', formula: 'ET0_norm = ET0 × f_unit', substituted: et0 + ' × ' + fEt0, value: et0MmDay, unit: 'mm/day' });
  const pMmDay = pEff * fP;
  steps.push({ step_no: 2, key: 'p_eff_mm_day', formula: 'P_eff_norm = P_eff × f_unit', substituted: pEff + ' × ' + fP, value: pMmDay, unit: 'mm/day' });
  const etC = kc * et0MmDay;
  steps.push({ step_no: 3, key: 'et_c', formula: 'ET_c = K_c × ET0', substituted: kc + ' × ' + et0MmDay, value: etC, unit: 'mm/day' });
  let iNet = etC - pMmDay;
  let clamped = false;
  if (iNet < 0) { iNet = 0; clamped = true; }
  steps.push({ step_no: 4, key: 'i_net', formula: clamped ? 'I_net = max(ET_c − P_eff, 0)' : 'I_net = ET_c − P_eff', substituted: etC + ' − ' + pMmDay, value: iNet, unit: 'mm/day' });
  let status = 'safe';
  let triggered = -1;
  if (iNet > 10) { status = 'critical'; triggered = 2; }
  else if (iNet > 8) { status = 'warning'; triggered = 1; }
  return { outputs: { et_c: etC, i_net: iNet }, steps: steps, status: status, triggered_threshold_index: triggered };
}

module.exports = { calculate };
