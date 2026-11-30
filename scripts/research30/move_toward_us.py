"""Research 30: on live candidates (A, B and C, every sport), did the market move from its first read toward our own number by the
last read before the start? Uses only stored numbers (playbook_candidates: own_value/market_value at first sight, last_market_value
at the last read). Games already started only. Read-only. Usage: move_toward_us.py <copy.duckdb>"""
import math
import sys
import duckdb

con = duckdb.connect(sys.argv[1], read_only=True)
rows = con.execute("""SELECT sport, market, own_value, market_value, last_market_value, grade FROM playbook_candidates
                      WHERE market <> 'prop' AND kickoff_utc < now() AND last_seen_utc > first_seen_utc
                        AND own_value IS NOT NULL AND market_value IS NOT NULL AND last_market_value IS NOT NULL""").fetchall()
print("| Sport | Market | Candidates | Moved | Toward ours | Away | Avg move toward ours (pts) | ±2se |")
groups = {}
for sp, m, own, mk, last, gr in rows:
    groups.setdefault((sp, m), []).append(math.copysign(1, own - mk) * (last - mk) if own != mk else 0.0)
    groups.setdefault((sp, "all"), []).append(math.copysign(1, own - mk) * (last - mk) if own != mk else 0.0)
for k in sorted(groups):
    xs = groups[k]
    mv = [x for x in xs if abs(x) > 1e-9]
    m = sum(xs) / len(xs)
    se = 2 * math.sqrt(sum((x - m) ** 2 for x in xs) / max(1, len(xs) - 1) / len(xs))
    print(f"| {k[0]} | {k[1]} | {len(xs)} | {len(mv)} | {sum(x > 0 for x in mv)} | {sum(x < 0 for x in mv)} | {m:+.2f} | ±{se:.2f} |")
