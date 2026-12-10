import os, sys
from bisect import bisect_right

def solve_case(N, W, items):
    # items: list of (weight, value). Filter usable, drop zero-value.
    usable = []
    total_w = 0
    total_v = 0
    for w, v in items:
        if w <= W and v > 0:
            usable.append((w, v))
            total_w += w
            total_v += v
    n = len(usable)
    if n == 0 or W == 0:
        return 0
    # Bound 4: everything fits.
    if total_w <= W:
        return total_v
    # Bound 3: meet in the middle for n <= 30.
    if n <= 30:
        return meet_in_middle(usable, W)
    # Choose between DP-over-capacity, DP-over-value, and Pareto frontier
    # by estimated cost. Frontier is usually far smaller than n*W.
    nw = n * W
    nv = n * total_v
    if nw <= 2000000 and nw <= nv:
        return dp_capacity(usable, W, n)
    if nv <= 2000000:
        return dp_value(usable, W, total_v, n)
    if nw <= 2000000:
        return dp_capacity(usable, W, n)
    return pareto(usable, W)

def meet_in_middle(items, W):
    n = len(items)
    h = n // 2
    A = items[:h]
    B = items[h:]
    # Enumerate A
    subs_a = [(0, 0)]
    for w, v in A:
        subs_a += [(sw + w, sv + v) for sw, sv in subs_a if sw + w <= W]
    # Prune A: sort by weight, keep strictly increasing value
    subs_a.sort()
    wa = []
    va = []
    best = -1
    for w, v in subs_a:
        if v > best:
            wa.append(w)
            va.append(v)
            best = v
    # Enumerate B and combine
    best_ans = 0
    subs_b = [(0, 0)]
    for w, v in B:
        subs_b += [(sw + w, sv + v) for sw, sv in subs_b if sw + w <= W]
    for w, v in subs_b:
        rem = W - w
        i = bisect_right(wa, rem) - 1
        if i >= 0:
            t = v + va[i]
            if t > best_ans:
                best_ans = t
    return best_ans

def dp_capacity(items, W, n):
    # dp[w] = max value achievable with capacity exactly w (or at most w).
    # Use -1 sentinel for unreachable? Values >= 0 so 0 is fine for unreachable
    # only if we treat dp as "at most" — standard 0/1 knapsack with dp[w] = max
    # value using capacity <= w works with dp initialized to 0.
    dp = [0] * (W + 1)
    for w, v in items:
        # iterate downward
        for cap in range(W, w - 1, -1):
            nv = dp[cap - w] + v
            if nv > dp[cap]:
                dp[cap] = nv
    return dp[W]

def dp_value(items, W, total_v, n):
    # dp[v] = min weight to achieve value exactly v. Answer = max v with dp[v] <= W.
    INF = 10**30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        for val in range(total_v, v - 1, -1):
            nw = dp[val - v] + w
            if nw < dp[val]:
                dp[val] = nw
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0

def pareto(items, W):
    # Frontier of (weight, value) Pareto-optimal pairs, sorted by weight,
    # values strictly increasing. Merge + prune per item.
    # Sort items by value density (value/weight) descending: high-density
    # items first keeps the frontier smaller, so later merges stay cheap.
    items = sorted(items, key=lambda iv: iv[1] / iv[0] if iv[0] else float('inf'), reverse=True)
    fw = [0]
    fv = [0]
    for w, v in items:
        # candidates: shift frontier by (w, v), drop over capacity
        cw = []
        cv = []
        for i in range(len(fw)):
            nw = fw[i] + w
            if nw > W:
                break
            cw.append(nw)
            cv.append(fv[i] + v)
        if not cw:
            continue
        # Merge fw/fv with cw/cv (both sorted by weight), prune dominated.
        # A pair is kept if its value exceeds every value at smaller-or-equal weight.
        mw = []
        mv = []
        i = j = 0
        best = -1
        lf, lc = len(fw), len(cw)
        while i < lf or j < lc:
            if j >= lc or (i < lf and fw[i] <= cw[j]):
                nw, nv = fw[i], fv[i]
                i += 1
            else:
                nw, nv = cw[j], cv[j]
                j += 1
            if nv > best:
                mw.append(nw)
                mv.append(nv)
                best = nv
        fw, fv = mw, mv
    return fv[-1] if fv else 0

def main():
    # Input is /input/<id>.in (the only file in /input). Output /output/<id>.out.
    in_dir = '/input'
    out_dir = '/output'
    names = [f for f in os.listdir(in_dir) if f.endswith('.in')]
    if not names:
        return
    in_path = os.path.join(in_dir, names[0])
    stem = names[0][:-3]
    out_path = os.path.join(out_dir, stem + '.out')
    with open(in_path, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        open(out_path, 'w').write('')
        return
    it = iter(nums)
    T = next(it)
    out_lines = []
    for _ in range(T):
        try:
            N = next(it); W = next(it)
        except StopIteration:
            break
        items = []
        for _ in range(N):
            try:
                w = next(it); v = next(it)
            except StopIteration:
                break
            items.append((w, v))
        out_lines.append(str(solve_case(N, W, items)))
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, 'w') as f:
        f.write('\n'.join(out_lines))
        if out_lines:
            f.write('\n')

if __name__ == '__main__':
    main()
