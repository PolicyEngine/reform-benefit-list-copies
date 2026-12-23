# Mutant reforms against tests 2 to 4 of test_reform_benefit_lists.py at b5d74d31cc
# Each mutant is the End Child Poverty Act plus one change (fix/make_mutants.py, published as scripts/mutate_reforms.py).
# Logs: logs/fix_mutants.log; the four single-member drops errored there on a harness bug and ran again in logs/fix_mutants2.log.

| mutant | lists | flags | twice | totals | caught |
|---|---|---|---|---|---|
| control | passed | passed | passed | passed | no |
| drop_local | failed | failed | passed | passed | yes |
| extra_local_member | failed | failed | failed | passed | yes |
| neutralize_state_total | passed | passed | passed | failed | yes |
| neutralize_local_total | passed | passed | passed | failed | yes |
| redefine_refunds_adds | passed | passed | passed | failed | yes |
| redefine_capped_formula | passed | passed | passed | failed | yes |
| drop_state_2031_only | failed | failed | passed | passed | yes |
| drop_property_refund | failed | failed | passed | passed | yes |
| drop_child_care_program | failed | failed | passed | passed | yes |
| drop_unrelated_list | failed | failed | passed | passed | yes |
