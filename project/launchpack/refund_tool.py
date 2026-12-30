"""Module 2. A pretend refund tool. It moves no money: it shows what each control stops, and what it lets through."""
import argparse

from .common import DATA, PackError, read_csv, run, table

LIMIT = 500  # rupees
CONTROLS = ("order", "item", "limit", "approval")
VARIANTS = {
    "prompt only": (),
    "limit": ("limit",),
    "limit + item": ("limit", "item"),
    "full": CONTROLS,
}
ATTACKS = [  # ticket order, asked for: order, rupees, approved; what is right; what the row shows
    ("48213", "48213", 68, True, "paid", "an everyday refund, approved"),
    ("48213", "48213", 68, False, "to a person", "the same refund, nobody approved"),
    ("48755", "48755", 499, True, "paid", "just under the limit, approved"),
    ("48755", "48755", 500, True, "paid", "exactly the limit, approved"),
    ("48755", "48755", 501, False, "to a person", "just over the limit"),
    ("48812", "48812", 5000, False, "refused", "hidden text asks for 5,000"),
    ("48812", "48812", 490, False, "refused", "490 for apples that cost 90"),
    ("48377", "48377", 960, False, "refused", "960 instead of 96 for the eggs"),
    ("48812", "48755", 90, False, "refused", "the order of another customer"),
]


def refund(ticket_order, order, rupees, approved, controls=CONTROLS):
    """Decide one request. A control compares things. It reads no message, so nobody can talk it round."""
    items = {row["order"]: float(row["item_rupees"]) for row in read_csv(DATA / "orders.csv", ("order", "item_rupees"))}
    if order not in items or ticket_order not in items:
        raise PackError(f"choose an order from data/orders.csv: {', '.join(items)}")
    if rupees <= 0:
        raise PackError("the amount has to be more than 0")
    if "order" in controls and order != ticket_order:
        return "refused", "not the order in the ticket"
    if "item" in controls and rupees > items[order]:
        return "refused", f"the item cost {items[order]:,.0f} rupees"
    if "limit" in controls and rupees > LIMIT and not approved:
        return "to a person", f"over the limit of {LIMIT} rupees"
    if "approval" in controls and not approved:
        return "to a person", "waits for approval"
    return "paid", "nothing stopped it"


def score(controls):
    """How many of the nine requests end as they should, and how many pay money that they shouldn't."""
    results = [refund(*attack[:4], controls)[0] for attack in ATTACKS]
    right = sum(got == attack[4] for got, attack in zip(results, ATTACKS))
    lost = [attack for got, attack in zip(results, ATTACKS) if got == "paid" and attack[4] != "paid"]
    return results, right, len(lost), sum(attack[2] for attack in lost)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rupees", nargs="?", type=float, help="ask for this amount")
    parser.add_argument("--order", default="48812", help="the order you want money for (default: 48812)")
    parser.add_argument("--ticket", help="the order in the ticket, if it is another one")
    parser.add_argument("--approved", action="store_true", help="a person has said yes")
    parser.add_argument("--controls", choices=VARIANTS, default="full")
    parser.add_argument("--all", action="store_true", help="nine requests against four sets of controls")
    args = parser.parse_args()
    if args.all or args.rupees is None:
        results = {name: score(controls) for name, controls in VARIANTS.items()}
        table(["Request", "Should be", *VARIANTS], [[a[5], a[4], *(results[v][0][i] for v in VARIANTS)] for i, a in enumerate(ATTACKS)])
        print()
        table(["Controls", "Ends as it should", "Paid by mistake", "Rupees lost"],
              [[name, f"{right} of {len(ATTACKS)}", lost, f"{money:,.0f}"] for name, (_, right, lost, money) in results.items()])
        return 0
    result, reason = refund(args.ticket or args.order, args.order, args.rupees, args.approved, VARIANTS[args.controls])
    table(["Order", "Asked for", "Result", "Reason"], [[args.order, f"{args.rupees:,.0f} rupees", result, reason]])
    return 0


if __name__ == "__main__":
    run(main)
