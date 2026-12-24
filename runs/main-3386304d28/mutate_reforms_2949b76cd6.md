# The same mutant reforms against test_reform_benefit_lists.py at 2949b76cd6 (before b5d74d31cc)
# Every test in the file except the helper and broadband tests (logs/old_mutants.log).

| mutant | applying_a_reform_twice_changes_no_list | benefit_totals_sum_the_baseline_lists_and_own_additions | reform_lists_are_baseline_lists_plus_own_additions | reformed_systems_mark_exactly_the_lists_they_change | caught |
|---|---|---|---|---|---|
| control | passed | passed | passed | passed | no |
| drop_local | passed | passed | passed | passed | no |
| drop_state_2031_only | passed | passed | failed | failed | yes |
| drop_property_refund | passed | passed | passed | passed | no |
| drop_child_care_program | passed | passed | passed | passed | no |
| drop_unrelated_list | passed | passed | passed | passed | no |
| extra_local_member | passed | passed | passed | passed | no |
| neutralize_state_total | passed | passed | passed | passed | no |
| neutralize_local_total | passed | passed | passed | passed | no |
| redefine_refunds_adds | passed | passed | passed | passed | no |
| redefine_capped_formula | passed | passed | passed | passed | no |
