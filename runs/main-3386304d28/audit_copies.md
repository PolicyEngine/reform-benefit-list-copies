## 3386304d28eeb148254313bc6c1b790c57749933 (3386304d28)

Baseline: household_benefits blocks 2022-01-01 (26 members), 2024-01-01 (27 members); spm_unit_benefits python (Python list) (78 members) plus `assigned_aca_ptc` if `parameters(period).gov.contrib.ubi_center.flat_tax.deduct_ptc`, `spm_unit_capped_housing_subsidy` if `not parameters(period).gov.hud.abolition`.

- **tx_rebate** `spm_unit_benefits`: 60 names in the copy.
  - vs baseline (Python list): leaves out 19: vt_aabd, nj_ssp, nh_ssp, pa_ssp, wy_ssp, or_ssp, nc_sa, mt_ssp, ok_ssp, oh_rss, ny_ssp, ri_ssp, ut_ssp, sd_ssp, va_ag, ia_ssa, wi_ssp, nv_oss, ca_state_supplement

- **end_child_poverty_act** `household_benefits`: 26 names in the copy.
  - vs baseline 2022-01-01: leaves out 1: household_health_benefits
  - vs baseline 2024-01-01: leaves out 2: commodity_supplemental_food_program, household_health_benefits

- **end_child_poverty_act** `spm_unit_benefits`: 35 names in the copy.
  - vs baseline (Python list): leaves out 46: in_ssp, ct_ssp, ga_ssp, al_ssp, ak_ssp, dc_ossp, id_aabd, vt_aabd, ky_ssp, de_ssp, fl_oss, nj_ssp, nh_ssp, pa_ssp, wy_ssp, or_ssp, nc_sa, mt_ssp, ok_ssp, oh_rss, ny_ssp, ri_ssp, ut_ssp, sd_ssp, va_ag, ia_ssa, ks_sspp, hi_oss, la_oss, md_paa, wa_ssp, wi_ssp, mi_ssp, me_ssp, mo_ssp, mn_msa, ne_aabd, nv_oss, ca_state_supplement, wa_child_care_subsidies, nm_ssi_state_supplement, sc_ssi_state_supplement, tx_ssi_state_supplement, wv_child_care_subsidies, wa_sfa, wa_rca; adds 2 the baseline lacks: acp, ebb
  - conditional appends differ: baseline [('assigned_aca_ptc', 'parameters(period).gov.contrib.ubi_center.flat_tax.deduct_ptc'), ('spm_unit_capped_housing_subsidy', 'not parameters(period).gov.hud.abolition')], copy [('aca_ptc', 'parameters(period).gov.contrib.ubi_center.flat_tax.deduct_ptc'), ('spm_unit_capped_housing_subsidy', 'not parameters(period).gov.hud.abolition')]

- **edaa_end_child_poverty_act** `household_benefits`: reads `list(parameters(period).gov.household.household_benefits)`, then appends ['ecpa_child_benefit']; no omission by construction.

- **edaa_end_child_poverty_act** `spm_unit_benefits`: 35 names in the copy.
  - vs baseline (Python list): leaves out 46: in_ssp, ct_ssp, ga_ssp, al_ssp, ak_ssp, dc_ossp, id_aabd, vt_aabd, ky_ssp, de_ssp, fl_oss, nj_ssp, nh_ssp, pa_ssp, wy_ssp, or_ssp, nc_sa, mt_ssp, ok_ssp, oh_rss, ny_ssp, ri_ssp, ut_ssp, sd_ssp, va_ag, ia_ssa, ks_sspp, hi_oss, la_oss, md_paa, wa_ssp, wi_ssp, mi_ssp, me_ssp, mo_ssp, mn_msa, ne_aabd, nv_oss, ca_state_supplement, wa_child_care_subsidies, nm_ssi_state_supplement, sc_ssi_state_supplement, tx_ssi_state_supplement, wv_child_care_subsidies, wa_sfa, wa_rca; adds 2 the baseline lacks: acp, ebb
  - conditional appends differ: baseline [('assigned_aca_ptc', 'parameters(period).gov.contrib.ubi_center.flat_tax.deduct_ptc'), ('spm_unit_capped_housing_subsidy', 'not parameters(period).gov.hud.abolition')], copy [('aca_ptc', 'parameters(period).gov.contrib.ubi_center.flat_tax.deduct_ptc'), ('spm_unit_capped_housing_subsidy', 'not parameters(period).gov.hud.abolition')]

- **boost_middle_class_tax_credit** `household_benefits`: 25 names in the copy.
  - vs baseline 2022-01-01: leaves out 1: household_health_benefits
  - vs baseline 2024-01-01: leaves out 2: commodity_supplemental_food_program, household_health_benefits

- **boost_middle_class_tax_credit** `spm_unit_benefits`: 34 names in the copy.
  - vs baseline (Python list): leaves out 46: in_ssp, ct_ssp, ga_ssp, al_ssp, ak_ssp, dc_ossp, id_aabd, vt_aabd, ky_ssp, de_ssp, fl_oss, nj_ssp, nh_ssp, pa_ssp, wy_ssp, or_ssp, nc_sa, mt_ssp, ok_ssp, oh_rss, ny_ssp, ri_ssp, ut_ssp, sd_ssp, va_ag, ia_ssa, ks_sspp, hi_oss, la_oss, md_paa, wa_ssp, wi_ssp, mi_ssp, me_ssp, mo_ssp, mn_msa, ne_aabd, nv_oss, ca_state_supplement, wa_child_care_subsidies, nm_ssi_state_supplement, sc_ssi_state_supplement, tx_ssi_state_supplement, wv_child_care_subsidies, wa_sfa, wa_rca; adds 2 the baseline lacks: acp, ebb
  - conditional appends differ: baseline [('assigned_aca_ptc', 'parameters(period).gov.contrib.ubi_center.flat_tax.deduct_ptc'), ('spm_unit_capped_housing_subsidy', 'not parameters(period).gov.hud.abolition')], copy [('aca_ptc', 'parameters(period).gov.contrib.ubi_center.flat_tax.deduct_ptc'), ('spm_unit_capped_housing_subsidy', 'not parameters(period).gov.hud.abolition')]

## 2949b76cd64f5f8884a0c3ff469fa82d441654b0 (2949b76cd6)

Baseline: household_benefits blocks 2022-01-01 (26 members), 2024-01-01 (27 members); spm_unit_benefits parameter 0000-01-01 (78 members) plus .

- **tx_rebate**: redefines neither aggregate.

- **end_child_poverty_act**: redefines neither aggregate.

- **edaa_end_child_poverty_act**: redefines neither aggregate.

- **boost_middle_class_tax_credit**: redefines neither aggregate.

