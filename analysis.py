import csv
from tempfile import TemporaryDirectory
from study_io import RAW, database, publish, query

MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()


def contacts():
    with (RAW / "bank-full.csv").open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source, delimiter=";"):
            if row["y"] not in ("yes", "no") or row["month"] not in MONTHS or not row["contact"]:
                raise ValueError("Invalid contact, month or subscription outcome")
            yield row["contact"], MONTHS.index(row["month"]), int(row["y"] == "yes")


def main():
    with TemporaryDirectory() as tmp:
        db = database(tmp)
        try:
            db.execute("CREATE TABLE contacts(channel TEXT, month INTEGER, subscribed INTEGER)")
            db.executemany("INSERT INTO contacts VALUES (?,?,?)", contacts())
            rows = query(db)
        finally:
            db.close()
    if not rows:
        raise ValueError("No campaign observations")
    total = sum(r["observations"] for r in rows)
    converted = sum(r["conversions"] for r in rows)
    largest = max(rows, key=lambda r: r["observations"])
    peak = max(rows, key=lambda r: r["rate"])
    publish([("Campaign records",f"{total:,}"), ("Subscriptions",f"{converted:,}"),
             ("Conversion rate",f"{100*converted/total:.2f}%")],
            dict(kind="bar", labels=[r["channel"] for r in rows], unit="%",
                 series=[dict(name="Subscription rate",values=[round(r["rate"],2) for r in rows])]),
            [f'Check the denominator behind the highest observed rate in {peak["channel"]} ({peak["conversions"]:,} of {peak["observations"]:,}).',
             f'Start volume checks with {largest["channel"]}, which contains {largest["observations"]:,} campaign records.',
             f'Compare each group with the pooled subscription rate of {100*converted/total:.2f}% and consider differences in targeting.'])


if __name__ == "__main__":
    main()
