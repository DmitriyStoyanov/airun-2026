# By-hand check of K 8.D.4 numbers (tutor-written, independent of the agent)
W, RPD, SAMPLE = 28, 100_000, 0.05
N = W * RPD
N_eval = N * SAMPLE
sec = W * 86400
for name, tgt, n in [("availability", .995, N), ("latency p95", .95, N), ("eval pass", .88, N_eval)]:
    b = 1 - tgt
    print(f"{name}: N={n:,.0f} budget={b*n:,.0f} max_burn={1/b:.2f}")
    for B in (2, 6, 14):
        print(f"   {B}x: empty in {W/B:.2f} d, trigger bad fraction={B*b:.4f}", "UNREACHABLE" if B*b > 1 else "ok")
# 1k/day low-volume case, eval 5% sampling
n_low = W*1000*SAMPLE
print("low volume eval N", n_low, "budget", (1-.88)*n_low)
print("low volume availability budget", (1-.995)*W*1000)
# expected bad events in long windows at 14x (1h) and 6x (6h), 100K/day
rph = RPD/24
for name, b in [("avail", .005), ("lat", .05), ("eval", .12)]:
    for B, h in [(14, 1), (6, 6), (2, 24)]:
        rate = rph if name != "eval" else rph*SAMPLE
        print(name, f"{B}x/{h}h expected bad events at 100K/day: {B*b*rate*h:,.1f}")
print("1k/day, 14x/1h availability bad events:", 14*.005*1000/24)
print("budget seconds avail (28d, time-based view):", .005*sec/3600, "h")
