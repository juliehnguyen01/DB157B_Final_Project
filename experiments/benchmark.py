"""
benchmark.py - indexed vs. non-indexed query performance (PostgreSQL).

Run from the repo root:
    python experiments/benchmark.py

Connection settings come from database.py (database "ecommerce_db"); any
PGHOST / PGUSER / PGPASSWORD / PGPORT environment variables also apply.

Outputs (in experiments/):
    results.csv, results.png, plans/<query>_<before|after>.txt
"""
import csv
import re
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from database import connect_database  # noqa: E402

EXP_DIR = ROOT / "experiments"
RUNS = 20  # timed runs per query per scenario (after one warm-up run)

INDEXES = [
    "idx_orders_customer_id", "idx_orders_order_date", "idx_orders_status",
    "idx_orders_customer_date", "idx_order_items_order_id",
    "idx_order_items_product_id",
]


def load_queries():
    text = (EXP_DIR / "performance_queries.sql").read_text()
    parts = re.split(r"^-- name:\s*(\S+)\s*$", text, flags=re.M)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}


def drop_indexes(cur):
    for idx in INDEXES:
        cur.execute(f"DROP INDEX IF EXISTS {idx};")
    cur.execute("ANALYZE;")


def create_indexes(cur):
    cur.execute((ROOT / "sql" / "indexes.sql").read_text())


def time_query(cur, sql):
    cur.execute(sql)
    cur.fetchall()  # warm-up
    times = []
    for _ in range(RUNS):
        start = time.perf_counter()
        cur.execute(sql)
        cur.fetchall()
        times.append((time.perf_counter() - start) * 1000)
    return times


def save_plan(cur, name, label, sql):
    cur.execute("EXPLAIN (ANALYZE, BUFFERS) " + sql)
    plan = "\n".join(row[0] for row in cur.fetchall())
    plan_dir = EXP_DIR / "plans"
    plan_dir.mkdir(exist_ok=True)
    (plan_dir / f"{name}_{label}.txt").write_text(plan)


def run_scenario(cur, label, queries):
    results = {}
    for name, sql in queries.items():
        times = time_query(cur, sql)
        save_plan(cur, name, label, sql)
        results[name] = (statistics.mean(times), statistics.stdev(times))
        print(f"[{label:>6}] {name:<36} {results[name][0]:9.3f} ms")
    return results


def write_csv(queries, before, after):
    with open(EXP_DIR / "results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["query", "before_ms", "before_std",
                    "after_ms", "after_std", "speedup"])
        for n in queries:
            b, a = before[n], after[n]
            w.writerow([n, f"{b[0]:.3f}", f"{b[1]:.3f}",
                        f"{a[0]:.3f}", f"{a[1]:.3f}", f"{b[0] / a[0]:.2f}x"])


def write_chart(queries, before, after):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    names = list(queries)
    x = list(range(len(names)))
    plt.figure(figsize=(10, 5))
    plt.bar([i - 0.2 for i in x], [before[n][0] for n in names], 0.4,
            label="No indexes")
    plt.bar([i + 0.2 for i in x], [after[n][0] for n in names], 0.4,
            label="With indexes")
    plt.xticks(x, [n.split("_")[0] for n in names])
    plt.yscale("log")
    plt.ylabel("Mean execution time (ms, log scale)")
    plt.title("Query time: indexed vs. non-indexed")
    plt.legend()
    plt.tight_layout()
    plt.savefig(EXP_DIR / "results.png", dpi=150)


def main():
    queries = load_queries()
    conn = connect_database()
    conn.autocommit = True
    cur = conn.cursor()

    drop_indexes(cur)
    before = run_scenario(cur, "before", queries)

    create_indexes(cur)
    after = run_scenario(cur, "after", queries)

    write_csv(queries, before, after)
    write_chart(queries, before, after)
    print("Wrote experiments/results.csv and experiments/results.png")
    conn.close()


if __name__ == "__main__":
    main()
