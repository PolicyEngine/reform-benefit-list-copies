"""Write a copy of test_reform_benefit_lists.py whose REFORMS holds mutants.

Each mutant is the End Child Poverty Act plus one change that drops or hides a
baseline program. The structural tests (2 to 4) must fail for every mutant
and pass for the control.

Usage: python mutate_reforms.py TREE OUT, then, from TREE,
  PYTHONPATH=TREE python -m pytest -q -rA OUT \
    -k "baseline_lists_plus or mark_exactly or twice or keep_every"
TREE is a policyengine-us checkout; this script only reads it.
"""
import re
import sys
from pathlib import Path

tree, out = Path(sys.argv[1]), Path(sys.argv[2])
tests = tree / "policyengine_us/tests"
text = (tests / "test_reform_benefit_lists.py").read_text()

MUTANTS = '''
from policyengine_core.periods import instant as _instant


def _ecpa_plus(change):
    class mutant(end_child_poverty_act):
        def apply(self):
            end_child_poverty_act.apply(self)
            change(self)

    return mutant


def _drop(path, member=None, start="2015-01-01", stop=None):
    # The member must be in the baseline list on the first day it is dropped.
    # CountryTaxBenefitSystem applies a reform twice, so the edit itself has to
    # tolerate a list that no longer holds it.
    assert member is None or member in system.parameters.get_child(path)(start), (
        path,
        member,
    )

    def change(reform):
        def modify(parameters):
            parameter = parameters.get_child(path)
            day = _instant(start)
            kept = [] if member is None else [m for m in parameter(day) if m != member]
            parameter.update(start=day, stop=None if stop is None else _instant(stop), value=kept)
            return parameters

        reform.modify_parameters(modify)

    return change


def _extra(path, member):
    def change(reform):
        def modify(parameters):
            parameter = parameters.get_child(path)
            day = _instant("2015-01-01")
            parameter.update(start=day, value=list(parameter(day)) + [member])
            return parameters

        reform.modify_parameters(modify)

    return change


def _neutralize(variable):
    def change(reform):
        reform.neutralize_variable(variable)

    return change


def _redefine_adds(variable):
    def change(reform):
        base = type(system.variables[variable])
        reform.update_variable(type(variable, (base,), {"adds": []}))

    return change


def _redefine_formula(variable):
    def change(reform):
        base = type(system.variables[variable])

        def formula(entity, period, parameters):
            return 0

        reform.update_variable(type(variable, (base,), {"formula": formula}))

    return change


def _first_member(path, day="2023-01-01"):
    return list(system.parameters.get_child(path)(day))[0]


MUTANT_CHANGES = {
    "control": lambda reform: None,
    "drop_local": _drop("gov.household.household_local_benefits"),
    "drop_state_2031_only": _drop(
        "gov.household.household_state_benefits", "wy_ssp", "2031-01-01", "2031-12-31"
    ),
    "drop_property_refund": _drop(
        "gov.states.household.state_property_tax_refunds",
        _first_member("gov.states.household.state_property_tax_refunds"),
        "2023-01-01",
    ),
    "drop_child_care_program": _drop(
        "gov.hhs.ccdf.child_care_subsidy_programs",
        _first_member("gov.hhs.ccdf.child_care_subsidy_programs"),
        "2023-01-01",
    ),
    "drop_unrelated_list": _drop(
        "gov.irs.credits.refundable",
        _first_member("gov.irs.credits.refundable"),
        "2023-01-01",
    ),
    "extra_local_member": _extra("gov.household.household_local_benefits", "wic"),
    "neutralize_state_total": _neutralize("household_state_benefits"),
    "neutralize_local_total": _neutralize("household_local_benefits"),
    "redefine_refunds_adds": _redefine_adds("state_property_tax_refunds"),
    "redefine_capped_formula": _redefine_formula("household_child_care_subsidies"),
}
REFORMS = {
    name: (_ecpa_plus(change), "ecpa_child_benefit")
    for name, change in MUTANT_CHANGES.items()
}
'''

start = text.index("REFORMS = {")
end = text.index("\n}\n", start) + 3
text = text[:end] + MUTANTS + text[end:]
text = text.replace(
    'Path(__file__).with_name("test_aggregate_list_integrity.py")',
    repr(str(tests / "test_aggregate_list_integrity.py")),
)
assert "with_name" not in text
out.write_text(text)
print(out)
