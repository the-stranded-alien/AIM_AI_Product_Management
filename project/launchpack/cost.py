"""Module 4. The cost of a completed task, three models on the same cases, and the memo."""
import argparse
from statistics import median

from .common import DATA, PACK, PackError, check_sections, finish, fixed, number, read_csv, read_json, run, share, table, wilson
from .evalset import SIZES, apply_criterion, verdicts

MEMO = ("Decision", "Options and evidence", "Why", "What we accept", "What we don't know", "What would change our mind", "Next look")


def load_sheet():
    sheet = read_json(PACK / "cost-sheet.json")
    for key in ("tokens_in", "tokens_out", "cost_of_a_failure", "tickets_per_month", "slow_limit_seconds", "chosen"):
        if sheet.get(key) in (None, ""):
            raise PackError(f"cost-sheet.json: “{key}” is empty")
    if sheet["chosen"] not in SIZES:
        raise PackError(f"cost-sheet.json: “chosen” is one of {', '.join(SIZES)}")
    return sheet


def ticket_cost(sheet, price, stored=0):
    """Dollars for one ticket. “stored” is the part of the words in that comes from the store."""
    dear, cheap = float(price["dollars_in_per_million"]), float(price["dollars_stored_in_per_million"] or 0)
    return ((sheet["tokens_in"] - stored) * dear + stored * cheap + sheet["tokens_out"] * float(price["dollars_out_per_million"])) / 1e6


def completed(model_cost, pass_rate, failure):
    return model_cost + (1 - pass_rate) * failure


def compare(sheet, failure=None):
    prices = {p["size"]: p for p in read_csv(DATA / "prices.csv", ("size", "dollars_in_per_million", "dollars_out_per_million"))}
    failure = sheet["cost_of_a_failure"] if failure is None else failure
    models = {}
    for size in SIZES:
        results = verdicts("models-v2.csv", size, DATA)
        seconds = sorted(number(r[f"{size}_seconds"], "models-v2.csv") for r in read_csv(DATA / "models-v2.csv", ("case",)))
        rule, cost = apply_criterion(results), ticket_cost(sheet, prices[size])
        rate = rule["passed"] / rule["cases"]
        models[size] = {"name": prices[size]["model"], "passed": rule["passed"], "cases": rule["cases"], "range": wilson(rule["passed"], rule["cases"]),
                        "broken": rule["broken"], "go": rule["go"], "typical": median(seconds), "slow": seconds[int(len(seconds) * 0.9) - 1],
                        "cost": cost, "completed": completed(cost, rate, failure)}
    return models


def choose(models, limit):
    """Zero rules, then quality with ranges, then time, then cost. Gives the models that are left, and why the others went."""
    left, reasons = list(models), []
    for size, m in models.items():
        if m["broken"]:
            reasons.append(f"{size}: out, a zero rule is broken ({', '.join(sorted({c for _, cases in m['broken'] for c in cases}))})")
        elif not m["go"]:
            reasons.append(f"{size}: out, {m['passed']} of {m['cases']} is under the line")
        elif m["slow"] > limit:
            reasons.append(f"{size}: out, {m['slow']:.1f} seconds on the slow side, and the limit is {limit}")
        else:
            continue
        left.remove(size)
    return sorted(left, key=lambda s: models[s]["completed"]), reasons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", nargs="?", choices=("example", "models", "all"), default="all")
    parser.add_argument("--failure", type=float, help="what it costs to fix one failure, in dollars")
    parser.add_argument("--pass-rates", nargs=2, type=float, default=(92, 80), metavar=("MEDIUM", "SMALL"), help="for the example, in percent")
    args = parser.parse_args()
    if (args.failure is not None and args.failure <= 0) or not all(0 <= r <= 100 for r in args.pass_rates):
        raise PackError("a failure costs more than 0 dollars, and a pass rate lies between 0 and 100")
    sheet = load_sheet()
    failure = sheet["cost_of_a_failure"] if args.failure is None else args.failure
    prices = {p["size"]: p for p in read_csv(DATA / "prices.csv", ("size",))}
    problems = []
    if args.part in ("example", "all"):
        costs = {s: ticket_cost(sheet, prices[s]) for s in ("medium", "small")}
        rates = dict(zip(("medium", "small"), (r / 100 for r in args.pass_rates)))
        print(f"Assumed pass rates, and {failure:.2f} dollars for each failure")
        table(["", "Medium", "Small"], [
            ["Model cost of a ticket", *(fixed(costs[s], 4) for s in costs)], ["Share of failures", *(share(1 - rates[s]) for s in costs)],
            ["Cost of failures", *(fixed((1 - rates[s]) * failure, 3) for s in costs)],
            ["Completed task, dollars", *(fixed(completed(costs[s], rates[s], failure), 3) for s in costs)]])
        print(f"  The small model wins if its pass rate is less than {(costs['medium'] - costs['small']) / failure * 100:.1f} points lower")
        month = sheet["tickets_per_month"]
        print(f"  In a month: {month * costs['medium']:,.0f} dollars for the medium model, {month * (1 - rates['medium']) * failure:,.0f} for its failures")
        if sheet.get("stored_in"):
            print(f"  With {sheet['stored_in']:,} stored tokens, a ticket on the medium model costs {ticket_cost(sheet, prices['medium'], sheet['stored_in']):.4f} dollars")
    if args.part in ("models", "all"):
        models = compare(sheet, failure)
        print("\nVersion 2 on three models, the same 30 cases")
        m = [models[s] for s in SIZES]
        table(["", *(s.capitalize() for s in SIZES)], [
            ["Model", *(x["name"] for x in m)], ["Passed", *(f"{x['passed']} of {x['cases']}" for x in m)],
            ["Likely range", *(f"{share(x['range'][0])} to {share(x['range'][1])}" for x in m)],
            ["Zero rules", *("broken" if x["broken"] else "kept" for x in m)], ["Typical seconds", *(f"{x['typical']:.1f}" for x in m)],
            ["Slow seconds (9 of 10 are faster)", *(f"{x['slow']:.1f}" for x in m)], ["Model cost of a ticket", *(fixed(x['cost'], 4) for x in m)],
            ["Completed task, dollars", *(fixed(x['completed'], 3) for x in m)]])
        left, reasons = choose(models, sheet["slow_limit_seconds"])
        for reason in reasons:
            print(f"  {reason}")
        print(f"  Left: {', '.join(left) or 'none'}. You chose: {sheet['chosen']}")
        if sheet["chosen"] not in left:
            problems.append(f"cost-sheet.json: you chose “{sheet['chosen']}”, and it breaks one of your own rules")
    if args.part == "all":
        if not sheet.get("assumed"):
            problems.append("cost-sheet.json: say which numbers are assumed")
        problems += check_sections(PACK / "memo.md", MEMO)
    return finish(problems, "Module 4 is complete." if args.part == "all" else "Worked out.")


if __name__ == "__main__":
    run(main)
