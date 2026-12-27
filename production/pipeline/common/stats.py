"""Statistics shared by the reliability reports and the validation protocol: agreement, its limits, and sample sizes.

Stdlib only. Every function is pure; the scripts that call it read the data and write the tables.

Agreement between two coders, nominal values, no gaps. `cells` is {(value_1, value_2): weight}; `layers` is the same per
stratum of the sample, {stratum: {(value_1, value_2): units coded}}, with `population` {stratum: units it stands for}.
    alpha(cells)            Krippendorff's alpha. 1 less the observed disagreement over the disagreement expected when all
                            values given are paired at random (the coincidence form, with the small-sample correction
                            n(n-1)). None when only one value occurs. For units that count once each.
    design_alpha(layers, population)   the same for a stratified sample. Weighting the cells and calling alpha would take
                            the weighted counts for counts of coded units, and an estimate of a square for the square of an
                            estimate; here every pair of values counts by the inverse of the chance of drawing both units.
    kappa(cells)            Cohen's kappa, for comparison with figures reported elsewhere. None when chance agreement is 1.
    exact_kappa(pairs)      percent agreement and kappa of a list of value pairs, worked out in fractions, with what they are made of.
    agree_kappa(rows)       (share with the same value, kappa) of (value_1, value_2, weight) rows: the same in floats, for the many
                            tables of a bootstrap.
    ac1(cells)              Gwet's AC1: chance agreement from the mean shares p_c, sum p_c (1 - p_c) / (q - 1) over the q
                            values used. It does not fall to 0 when nearly all units have one value, as alpha and kappa do.
    class_figures(cells, value)   precision, recall and F1 of one value, the first coder taken as the reference.
    distinctions(cells)     {value: cells of "value against every other value"}: the binary distinctions within a variable.
    lowest_distinction(cells)   (value, alpha) of the distinction with the lowest alpha; None when no alpha is defined.

Limits. They are for the population that the sample stands for, not for other tools that might have been coded.
    bootstrap(...)          percentile limits, every series on the same draws (Hayes and Krippendorff 2007 bootstrap alpha this
                            way, over units). A stratum coded in full is the same in every draw: there is no doubt from
                            sampling in it. A sampled stratum is drawn again without replacement from a population of its
                            size, made of copies of its units; a stratum with no stated size, with replacement.
    cp_upper(k, n, level)   Clopper-Pearson upper limit for a binomial proportion (one-sided, `level` in the upper tail).
    hyper_max(seen, drawn, of, level)   the largest number of differing units among `of` that a simple random draw of
                            `drawn` units, `seen` of them differing, does not rule out (one-sided, exact).
    lowest_case(...)        agreement if the population held as many differing units as the sample does not rule out: a
                            stratum coded in full counts as it is, a sampled one by hyper_max, one without a stated size by
                            cp_upper. The unseen differences lie between the two commonest values, where they cost most,
                            and the expected disagreement moves with them. One estimator for this pack and the evidence
                            scale's (evidence/blind_agreement.py), which differ in `level` only.

Shares
    calibrated_share(...)   a share from the model's codes of all units, corrected with a reference coder's codes of a
                            stratified sample, with a conservative interval that does not collapse.

Sample sizes (sample_size.py)
    binom_cdf(k, n, p), binom_pmf(n, p)   the binomial distribution.
    pass_chance(...)        the chance that a simple random sample of n units passes: two pairs of codings (two people, and a
                            model against their resolved coding), each with the same true alpha, both show alpha at the point
                            value and its lowest case at the minimum, and the sample holds enough units of the category.
                            Worked out in full, with the expected disagreement estimated in each sample as it would be.
    n_pass(...)             the smallest n (in steps) from which that chance stays at `power` or above.
    layered_pass(...)       the same chance for a stratified sample of a frame of N units: units that the model puts in the
                            category, all or some, and a simple random sample of the rest. A seeded simulation.
    design_effect(icc, size)    1 + (size - 1) icc: how much a sample must grow when the tools of one body are alike.
    cluster_effect(values, bodies)   the design effect found in data, by drawing bodies instead of units.
    cluster_size(counts, share)   the number of sampled tools in the body of a sampled tool, on average.
    wilson(x, n, z)         the Wilson score interval for a proportion.
    n_wilson(p, half, z)    the smallest n whose Wilson interval around p has half-width at most `half`.
    n_rectified(r, half, N, z)  the smallest simple random sample of human-coded units for a share corrected with model
                            codes held for all N units (a difference estimator): half-width z * sqrt((1 - n/N) r / n), where
                            r is the share of units on which model and human differ.
    neyman(layers, half, z) the smallest stratified sample for the same share, and its split: Neyman's allocation, a stratum
                            that would need more units than it has being coded in full.
    n_positives(m, p, power, N)   the smallest simple random sample that holds m units of a category of prevalence p with
                            probability `power`; None when a frame of N units holds fewer than m.
"""
import math
import random
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from functools import lru_cache

Z95 = 1.959963984540054  # the 0.975 quantile of the standard normal distribution


# ------------------------------------------------------------------------------------------------------------ agreement
def cells_of(pairs, weights=None):
    """{(value_1, value_2): weight} from a list of value pairs, each counting weights[i] times (1 when weights is None)."""
    out = Counter()
    for i, (a, b) in enumerate(pairs):
        out[(a, b)] += 1.0 if weights is None else float(weights[i])
    return out


def alpha(cells):
    """Krippendorff's alpha for two coders, nominal values, no gaps. None when fewer than two values occur or no units."""
    units = sum(cells.values())
    if units <= 0:
        return None
    values = Counter()
    for (a, b), w in cells.items():
        values[a] += w
        values[b] += w
    total = 2 * units
    seen = sum(w for (a, b), w in cells.items() if a != b) / units
    if total <= 1:
        return None
    expected = 1 - sum(v * (v - 1) for v in values.values()) / (total * (total - 1))
    if expected <= 1e-12:
        return None
    return 1 - seen / expected


def design_alpha(layers, population):
    """Krippendorff's alpha for the population behind a stratified sample (module docstring). It equals alpha() when every
    unit was coded, and for a single stratum with no stated size (None), where the sample speaks for itself."""
    size = {h: sum(c.values()) for h, c in layers.items()}
    if None in population.values() and len(layers) > 1:
        raise ValueError("a stratum with no stated size cannot be combined with others")
    full = {h: size[h] if population[h] is None else population[h] for h in layers}
    N = sum(full.values())
    if N < 1 or not all(size.values()):
        return None
    differ, same, totals = 0.0, 0.0, {}
    for h, cells in layers.items():
        w, count, squares = full[h] / size[h], Counter(), 0.0
        for (a, b), k in cells.items():
            if a == b:
                count[a] += 2 * k
                squares += 4 * k
                same += w * 2 * k                                  # the two values of one unit
            else:
                count[a] += k
                count[b] += k
                squares += 2 * k
                differ += w * k
        pairs = w * w if size[h] < 2 else full[h] * (full[h] - 1) / (size[h] * (size[h] - 1))
        same += pairs * (sum(v * v for v in count.values()) - squares)   # values of two units of the stratum
        totals[h] = {v: w * k for v, k in count.items()}
    for h, g in ((h, g) for h in totals for g in totals if h != g):       # ... and of two units of different strata
        same += sum(k * totals[g].get(v, 0.0) for v, k in totals[h].items())
    expected = 1 - same / (2 * N * (2 * N - 1))
    return None if expected <= 1e-12 else 1 - differ / N / expected


def kappa(cells):
    """Cohen's kappa. None when chance agreement is 1 or there are no units."""
    n = sum(cells.values())
    if n <= 0:
        return None
    first, second = Counter(), Counter()
    same = 0.0
    for (a, b), w in cells.items():
        first[a] += w
        second[b] += w
        if a == b:
            same += w
    chance = sum(first[c] * second[c] for c in set(first) | set(second)) / (n * n)
    if abs(1 - chance) < 1e-12:
        return None
    return (same / n - chance) / (1 - chance)


def exact_kappa(pairs):
    """{'n', 'agree', 'percent', 'p_o', 'p_e', 'kappa', 'categories'} of a list of (first, second) values. percent is 0 to 100;
    p_o and p_e, the observed and the chance agreement, are fractions; categories are the values that either coder used, sorted.
    kappa is a float, None when p_e is 1. Without pairs only n, agree and categories have a value."""
    n = len(pairs)
    categories = sorted({v for p in pairs for v in p})
    if n == 0:
        return {"n": 0, "agree": 0, "percent": None, "p_o": None, "p_e": None, "kappa": None, "categories": categories}
    agree = sum(a == b for a, b in pairs)
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    p_o, p_e = Fraction(agree, n), sum(Fraction(first[c] * second[c], n * n) for c in categories)
    return {"n": n, "agree": agree, "percent": 100 * float(p_o), "p_o": p_o, "p_e": p_e,
            "kappa": None if p_e == 1 else float((p_o - p_e) / (1 - p_e)), "categories": categories}


def agree_kappa(rows):
    """(share with the same value, Cohen's kappa) of (first value, second value, weight) rows. Kappa is None when both used one
    and the same value throughout; both are None without units."""
    total = same = 0
    first, second = {}, {}
    for a, b, k in rows:
        total += k
        first[a] = first.get(a, 0) + k
        second[b] = second.get(b, 0) + k
        if a == b:
            same += k
    if not total:
        return None, None
    chance = sum(k * second.get(a, 0) for a, k in first.items())
    return same / total, None if chance == total * total else (total * same - chance) / (total * total - chance)


def ac1(cells):
    """Gwet's AC1. None when fewer than two values are used."""
    n = sum(cells.values())
    share = Counter()
    for (a, b), w in cells.items():
        share[a] += w / 2
        share[b] += w / 2
    if n <= 0 or len(share) < 2:
        return None
    chance = sum(k / n * (1 - k / n) for k in share.values()) / (len(share) - 1)
    return (sum(w for (a, b), w in cells.items() if a == b) / n - chance) / (1 - chance)


def class_figures(cells, value):
    """(precision, recall, F1) of `value` in the second coding, the first taken as the reference. F1 treats the two alike: it
    is the share of positive agreement. A figure whose denominator is 0 is None."""
    both = cells.get((value, value), 0)
    first = sum(w for (a, _), w in cells.items() if a == value)
    second = sum(w for (_, b), w in cells.items() if b == value)
    return (both / second if second else None, both / first if first else None,
            2 * both / (first + second) if first + second else None)


def distinctions(cells):
    """{value: binary cells}: each value against every other value (Krippendorff 2004, recommendation 4)."""
    values = sorted({a for a, _ in cells} | {b for _, b in cells})
    out = {}
    for v in values:
        binary = Counter()
        for (a, b), w in cells.items():
            binary[(a == v, b == v)] += w
        out[v] = binary
    return out


def lowest_distinction(cells):
    """(value, alpha) of the distinction with the lowest defined alpha, or None when none is defined."""
    found = [(a, v) for v, c in distinctions(cells).items() for a in [alpha(c)] if a is not None]
    if not found:
        return None
    a, v = min(found)
    return v, a


def disagreements(cells):
    return sum(w for (a, b), w in cells.items() if a != b)


# --------------------------------------------------------------------------------------------------------------- limits
def percentile(sorted_values, share):
    """The value at `share` of a sorted list (the convention of evidence/blind_agreement.py)."""
    if not sorted_values:
        return None
    return sorted_values[min(len(sorted_values) - 1, int(share * len(sorted_values)))]


def bootstrap(series, strata, population, draws, seed, functions):
    """Percentile bootstrap over units within strata, every series on the same draws (module docstring).

    series     {name: [ (value_1, value_2) or None for each unit ]}, units in one fixed order;
    strata     [stratum of each unit], in the same order;
    population {stratum: units it stands for, or None};
    functions  {name: {figure: f(layers) -> number or None}}, the figures of each series.
    Returns {name: {figure: sorted list of values}}. A draw where a figure is None is left out of that figure.
    """
    groups = {}
    for i, h in enumerate(strata):
        groups.setdefault(h, []).append(i)
    fixed = {h for h, ids in groups.items() if population[h] == len(ids)}
    rng = random.Random(seed)
    got = {name: {f: [] for f in functions[name]} for name in series}
    known = {name: {} for name in series}          # the figures of a table already met: most draws repeat one
    for _ in range(draws):
        drawn = {}
        for h in sorted(groups):
            ids, of = groups[h], population[h]
            if h in fixed:
                continue
            if of is None:
                drawn[h] = [ids[int(rng.random() * len(ids))] for _ in ids]
            else:
                copies, extra = divmod(of, len(ids))
                drawn[h] = rng.sample(ids * copies + rng.sample(ids, extra), len(ids))
        for name, units in series.items():
            layers = {h: Counter(units[i] for i in ids) for h, ids in drawn.items()}
            key = tuple((h, frozenset(c.items())) for h, c in layers.items())
            if key not in known[name]:
                layers.update({h: Counter(units[i] for i in groups[h]) for h in fixed})
                for c in layers.values():
                    c.pop(None, None)
                known[name][key] = {f: fn(layers) for f, fn in functions[name].items()}
            for f, x in known[name][key].items():
                if x is not None:
                    got[name][f].append(x)
    return {name: {f: sorted(v) for f, v in figs.items()} for name, figs in got.items()}


def merged(layers, population):
    """The weighted cells of a stratified sample: each unit counts population / units coded."""
    out = Counter()
    for h, cells in layers.items():
        n = sum(cells.values())
        for pair, k in cells.items():
            out[pair] += k if population[h] is None else k * population[h] / n
    return out


def against_rest(layers, value):
    """The layers of the binary distinction `value` against every other value."""
    out = {}
    for h, cells in layers.items():
        out[h] = Counter()
        for (a, b), k in cells.items():
            out[h][(a == value, b == value)] += k
    return out


def binom_cdf(k, n, p):
    """P(K <= k), K ~ Binomial(n, p), summed in log space."""
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    if p <= 0:
        return 1.0
    if p >= 1:
        return 0.0
    lp, lq = math.log(p), math.log1p(-p)
    total = 0.0
    for j in range(k + 1):
        total += math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * lp + (n - j) * lq)
    return min(1.0, total)


def binom_pmf(n, p):
    """[(k, P(K = k))] for K ~ Binomial(n, p), without the values too unlikely to matter (below 1e-10)."""
    if n == 0 or p <= 0:
        return [(0, 1.0)]
    if p >= 1:
        return [(n, 1.0)]
    lp, lq, top = math.log(p), math.log1p(-p), math.lgamma(n + 1)
    at = lambda k: math.exp(top - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * lp + (n - k) * lq)  # noqa: E731
    mode = min(n, int((n + 1) * p))
    out = [(mode, at(mode))]
    for step in (-1, 1):
        k = mode + step
        while 0 <= k <= n and (x := at(k)) >= 1e-10:
            out.append((k, x))
            k += step
    return sorted(out)


@lru_cache(maxsize=None)
def cp_upper(k, n, level=0.025):
    """Clopper-Pearson upper limit for k successes in n: the p at which P(K <= k) = level. 1 when k = n."""
    if k >= n:
        return 1.0
    lo, hi = k / n, 1.0
    x = min(1 - 1e-9, wilson(k, n)[1])
    top = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k)
    for _ in range(200):                                  # Newton's steps, kept inside a bracket that always holds the root
        gap = binom_cdf(k, n, x) - level
        lo, hi = (x, hi) if gap > 0 else (lo, x)
        slope = math.exp(top + k * math.log(x) + (n - k - 1) * math.log1p(-x))
        step = x + gap / slope if slope > 0 else hi
        if abs(step - x) < 1e-14 or hi - lo < 1e-14:
            break
        x = step if lo < step < hi else (lo + hi) / 2
    return x


_LOG_FACTORIAL = [0.0]


def _hyper_log(of, marked, drawn, k):
    """The logarithm of the chance that a simple random draw of `drawn` units among `of` holds k of the `marked` ones."""
    f = _LOG_FACTORIAL
    while len(f) <= of:
        f.append(f[-1] + math.log(len(f)))
    return (f[marked] - f[k] - f[marked - k] + f[of - marked] - f[drawn - k] - f[of - marked - drawn + k]
            - f[of] + f[drawn] + f[of - drawn])


@lru_cache(maxsize=None)
def hyper_max(seen, drawn, of, level=0.025):
    """The largest number d of differing units among `of` with P(at most `seen` differing in a draw of `drawn`) >= level."""
    def ruled_out(d):                                       # the chance falls as d rises
        return sum(math.exp(_hyper_log(of, d, drawn, k)) for k in range(max(0, drawn - of + d), min(seen, d, drawn) + 1)) < level
    return seen - 1 + bisect_left(range(seen, of - drawn + seen + 1), True, key=ruled_out)


def lowest_case(layers, population, level=0.025, more=None):
    """What the sample can't rule out (module docstring): {"seen": units that differ in the sampled strata, "most": the most
    that can differ there, "alpha", "kappa": agreement in the population if so many do, "cells": that population}.

    With several sampled strata each limit is taken at level / their number, so that all hold together at `level`. `more`
    {stratum: units} asks what the answer would be if so many further units had been coded and none of them differed."""
    sampled = [h for h, c in layers.items() if population[h] is None or population[h] > sum(c.values())]
    values = Counter()
    for cells in layers.values():
        for (a, b), k in cells.items():
            values[a] += k
            values[b] += k
    first, second = ([v for v, _ in values.most_common(2)] + [None])[:2]
    out, seen_all, most_all = Counter(), 0, 0
    for h, cells in layers.items():
        n, seen = sum(cells.values()), disagreements(cells)
        if h not in sampled:
            out.update(cells)
            continue
        of, extra = population[h], (more or {}).get(h, 0)
        share = level / len(sampled)
        most = cp_upper(seen, n, share) * n if of is None else hyper_max(seen, n + extra, of, share)
        seen_all, most_all = seen_all + seen, most_all + most
        of = n if of is None else of
        for (a, b), k in cells.items():
            if a == b:
                out[(a, b)] += k * (of - most) / (n - seen)
        half = most / 2 if population[h] is None else most // 2
        out[(first, second)] += most - half
        out[(second, first)] += half
    return {"seen": seen_all, "most": most_all, "alpha": alpha(out) if second is not None else None,
            "kappa": kappa(out) if second is not None else None, "cells": out}


def calibrated_share(strata, level=0.025):
    """A share of all units, from the model's codes of every unit and a reference coder's codes of a stratified sample.

    strata  {stratum: (coded, unseen)}: coded [(model, reference)] for the units that the reference coder coded, unseen
            [model] for the others. A code is 1 or 0; the model's is None where it was left open.
    Returns shares, as (low, high) with every open code read as 0 and as 1:
        model        the model's own share;
        corrected    the model's share plus the weighted mean difference between reference and model, stratum by stratum;
        conservative the units that were coded count as the reference coded them. Of the others, as many may differ from the
                     model as the sampled units do not rule out (hyper_max), each only in the direction its code allows; the
                     most is worked out for each stratum and added up. An open code may go either way.
    and reference (the reference's share, weighted), its standard error, the standard error of corrected (sampled strata
    only), seen and possible (differing units in the sampled strata: found, and the most there can be), and open (the
    number of open codes)."""
    N = sum(len(coded) + len(unseen) for coded, unseen in strata.values())
    sampled = sum(1 for _, unseen in strata.values() if unseen)
    as_read = lambda code, open_as: open_as if code is None else code  # noqa: E731
    model, corrected, bounds = [0.0, 0.0], [0.0, 0.0], [0.0, 0.0]
    reference = var_reference = var_corrected = 0.0
    seen_all = possible_all = open_ = 0
    for coded, unseen in strata.values():
        n, of = len(coded), len(coded) + len(unseen)
        w = of / n
        open_ += sum(m is None for m, _ in coded) + sum(m is None for m in unseen)
        reference += w * sum(y for _, y in coded)
        for i in (0, 1):
            whole = sum(as_read(m, i) for m, _ in coded) + sum(as_read(m, i) for m in unseen)
            model[i] += whole
            corrected[i] += whole + w * sum(y - as_read(m, i) for m, y in coded)
            bounds[i] += sum(y for _, y in coded) + sum(as_read(m, i) for m in unseen)
        if not unseen:
            continue
        closed = [(m, y) for m, y in coded if m is not None]
        left = [m for m in unseen if m is not None]
        seen = sum(m != y for m, y in closed)
        most = hyper_max(seen, len(closed), len(closed) + len(left), level / sampled) if closed else len(left)
        seen_all, possible_all, room = seen_all + seen, possible_all + most, most - seen
        bounds[0] -= min(room, sum(left))                       # a unit can only leave the share ...
        bounds[1] += min(room, len(left) - sum(left))           # ... or join it
        if n > 1:
            for values, which in (([y for _, y in coded], 0), ([y - as_read(m, 0) for m, y in coded], 1)):
                mean = sum(values) / n
                spread = of * of * (1 - n / of) * sum((v - mean) ** 2 for v in values) / (n - 1) / n
                var_reference += spread if which == 0 else 0
                var_corrected += spread if which == 1 else 0
    return {"model": tuple(x / N for x in model), "corrected": tuple(x / N for x in corrected),
            "conservative": tuple(x / N for x in bounds), "reference": reference / N, "reference_se": math.sqrt(var_reference) / N,
            "corrected_se": math.sqrt(var_corrected) / N, "seen": seen_all, "possible": possible_all, "open": open_}


# --------------------------------------------------------------------------------------------------------- sample sizes
POINT, LEAST = 0.800, 0.667        # Krippendorff's two customary values for alpha (2004, p. 429)


def _alpha2(n, k, ones):
    """alpha() of a two-valued field from three counts: n units, k of them differing, `ones` 1s among the 2n values."""
    zeros = 2 * n - ones
    expected = 1 - (ones * (ones - 1) + zeros * (zeros - 1)) / (2 * n * (2 * n - 1))
    return -1.0 if expected <= 1e-12 else 1 - k / n / expected


@lru_cache(maxsize=None)
def _fewest_ones(n, point, least, level):
    """For k = 0, 1, ... differing units among n: the fewest 1s (up to n) with which alpha is at least `point` and its
    lowest case at least `least`. It ends before the first k that no number of 1s can carry."""
    out = []
    for k in range(n):
        most = cp_upper(k, n, level) * n

        def passes(ones):
            low = (ones - k) * (n - most) / (n - k) + most
            return _alpha2(n, k, ones) >= point and _alpha2(n, most, low) >= least
        if not passes(n):
            return out
        out.append(bisect_left(range(k, n + 1), True, key=passes) + k)
    return out


def rates(p, alpha_true):
    """The chance that two codings differ on a unit in the category, and on one outside it, when both give the category to a
    share p of units and their alpha is alpha_true: half of the disagreement (1 - alpha_true) 2p(1 - p) lies on each side."""
    return (1 - alpha_true) * (1 - p), (1 - alpha_true) * p


def pass_chance(n, p, alpha_true, units=0, point=POINT, least=LEAST, level=0.025):
    """The chance that a simple random sample of n units from a large population passes (module docstring). Two people code
    each unit and their differences are resolved either way with equal chance; the model's codes differ from the resolved
    coding as often as the people differ from each other. `units` is the number of units of the category that the resolved
    coding must hold. With the units of the category given, the two pairs of codings are independent and alike, so the
    chance is the mean of the square of one pair's."""
    if not 0 < p <= 0.5 or not 0 < alpha_true <= 1:
        raise ValueError("p is the share of the rarer side, above 0 and at most 0.5, and alpha_true lies above 0")
    inside, outside = rates(p, alpha_true)
    fewest, total = _fewest_ones(n, point, least, level), 0.0

    def passes(r, e1, e0):
        k, ones = e1 + e0, 2 * r - e1 + e0
        return k < len(fewest) and fewest[k] <= ones <= 2 * n - fewest[k]
    for r, chance in binom_pmf(n, p):
        if r < units:
            continue
        missed, wrong = binom_pmf(r, inside), binom_pmf(n - r, outside)
        cumulative, running = {}, 0.0
        for k, x in wrong:
            running += x
            cumulative[k] = running
        low, high, one = wrong[0][0], wrong[-1][0], 0.0
        e0 = high
        for e1, x in missed:                       # with more units missed, fewer wrongly included ones are allowed
            while e0 >= low and not passes(r, e1, e0):
                e0 -= 1
            if e0 < low:
                break
            one += x * cumulative[e0]
        total += chance * one * one
    return total


def n_pass(p, alpha_true, units=0, power=0.8, step=5, stop=5000, **rule):
    """The smallest multiple of `step` from which pass_chance is at least `power` for three steps running; None beyond `stop`.
    The chance rises with n but for small jumps, so a bisection finds the neighbourhood, and every step in it is tried."""
    known = {}

    def enough(i):
        if i not in known:
            known[i] = pass_chance(i * step, p, alpha_true, units, **rule) >= power
        return known[i]
    low, high = 1, stop // step
    if not enough(high):
        return None
    while high - low > 1:
        mid = (low + high) // 2
        low, high = (low, mid) if enough(mid) else (mid, high)
    i = max(1, high - 6)
    while not all(enough(j) for j in (i, i + 1, i + 2)):
        i += 1
    return i * step


def _cumulative(pmf):
    values, sums, running = [], [], 0.0
    for k, x in pmf:
        running += x
        values.append(k)
        sums.append(running)
    return values, sums


@lru_cache(maxsize=None)
def _binomial(n, p):
    return _cumulative(binom_pmf(n, p))


@lru_cache(maxsize=None)
def _hypergeometric(of, marked, drawn):
    return _cumulative([(k, math.exp(_hyper_log(of, marked, drawn, k)))
                        for k in range(max(0, drawn - of + marked), min(marked, drawn) + 1)])


def _draw(table, u):
    values, sums = table
    return values[min(len(values) - 1, bisect_left(sums, u * sums[-1]))]


def layered_pass(N, p, alpha_true, inside, outside, units=20, draws=2000, seed=20261225, point=POINT, least=LEAST, level=0.025):
    """The chance that a stratified sample of a frame of N units passes, by a seeded simulation: `inside` of the units that the
    model puts in the category (all of them when there are no more) and a simple random sample of `outside` of the others,
    each coded by two people. Agreement is design_alpha and lowest_case. The category must hold `units` units in the sample,
    or every unit that the model puts in it must have been coded."""
    rng, (q1, q0), K = random.Random(f"{seed}/{N}/{p}/{alpha_true}/{inside}/{outside}").random, rates(p, alpha_true), round(p * N)
    known, passed = {}, 0

    def agree(parts):
        """parts: per stratum (units, units coded, units on which the two differ, 1s among the values)."""
        differ = same = worst = ones = 0.0
        totals = []
        for of, n, k, t in parts:
            if not n:
                continue
            w, both = of / n, (t - k) / 2
            none = n - k - both
            pairs = w * w if n < 2 else of * (of - 1) / (n * (n - 1))
            z = 2 * n - t
            differ += w * k
            same += 2 * w * (both + none) + pairs * (t * t - 4 * both - k + z * z - 4 * none - k)
            totals.append((w * t, w * z))
            most = k if of == n else hyper_max(k, n, of, level)
            worst += most
            ones += 2 * both * (of - most) / (n - k) + most if n > k else most
        for i, (x, y) in enumerate(totals):
            same += sum(x * a + y * b for j, (a, b) in enumerate(totals) if j != i)
        expected = 1 - same / (2 * N * (2 * N - 1))
        return expected > 1e-12 and 1 - differ / N / expected >= point and _alpha2(N, worst, ones) >= least

    def check(parts):
        if parts not in known:
            known[parts] = agree(parts)
        return known[parts]
    for _ in range(draws):
        missed, wrong = _draw(_binomial(K, q1), rng()), _draw(_binomial(N - K, q0), rng())
        N1 = K - missed + wrong
        N0, n1 = N - N1, min(N1, inside)
        n0 = min(N0, outside)
        x1 = K - missed if n1 == N1 else _draw(_hypergeometric(N1, K - missed, n1), rng())
        x0 = missed if n0 == N0 else _draw(_hypergeometric(N0, missed, n0), rng())
        if x1 + x0 < units and n1 < N1:
            continue
        # the model says 1 in the first stratum and 0 in the second; the resolved coding has x1 and x0 units at 1
        if not check(((N1, n1, n1 - x1, n1 + x1), (N0, n0, x0, x0))):
            continue
        people = []
        for of, n, x in ((N1, n1, x1), (N0, n0, x0)):
            a, b = _draw(_binomial(x, q1), rng()), _draw(_binomial(n - x, q0), rng())
            people.append((of, n, a + b, 2 * x - a + b))
        passed += check(tuple(people))
    return passed / draws


def neyman(layers, half, z=Z95):
    """[units to code in each stratum] so that a total over the strata, as a share of all units, has 95% half-width at most
    `half`: Neyman's allocation, n_h in proportion to N_h S_h. layers: [(N_h, S_h)], with S_h the standard deviation of what
    is measured there. A stratum that would need more units than it has is coded in full, and the rest is worked out again."""
    N, full = sum(of for of, _ in layers), set()
    while True:
        rest = [i for i in range(len(layers)) if i not in full]
        total = sum(layers[i][0] * layers[i][1] for i in rest)
        need = total * total / ((half / z * N) ** 2 + sum(layers[i][0] * layers[i][1] ** 2 for i in rest)) if rest else 0
        want = {i: need * layers[i][0] * layers[i][1] / total if total else 0 for i in rest}
        over = {i for i in rest if want[i] > layers[i][0]}
        if not over:
            return [layers[i][0] if i in full else math.ceil(want[i] - 1e-9) for i in range(len(layers))]
        full |= over


def n_layered(N, p, alpha_true, power=0.8, step=5, **kw):
    """(units inside, units outside) of the smallest stratified sample whose layered_pass reaches `power`, split as Neyman's
    allocation splits it, with at least 20 units inside or all there are; None when coding the whole frame does not reach it."""
    (q1, q0), K = rates(p, alpha_true), round(p * N)
    s1, s0 = K * math.sqrt(q1 * (1 - q1)), (N - K) * math.sqrt(q0 * (1 - q0))

    def split(n):
        inside = min(K, max(20, round(n * s1 / (s1 + s0))))
        return (N if inside == K else inside), min(N - K, max(1, n - inside))
    chance = lambda n: layered_pass(N, p, alpha_true, *split(n), **kw)  # noqa: E731
    if layered_pass(N, p, alpha_true, N, N, **kw) < power:
        return None
    low, high = 25, N
    while high - low > step:
        mid = (low + high) // 2
        low, high = (low, mid) if chance(mid) >= power else (mid, high)
    inside, outside = split(high)
    return min(inside, K), outside


def design_effect(icc, size):
    return 1 + (size - 1) * icc


def cluster_effect(values, bodies, draws=4000, seed=20261225):
    """The design effect found in data: the variance of a share when whole bodies are drawn again with replacement, over its
    variance when units are (the two bootstraps of the discovery protocol, section 7). values: 0 or 1 for each unit;
    bodies: the body of each. Below 1, the units of a body differ more than chance would have them."""
    rng, groups = random.Random(seed).random, {}
    for v, b in zip(values, bodies):
        groups.setdefault(b, []).append(v)
    sums = [(sum(g), len(g)) for g in groups.values()]
    n, k, share = len(values), len(sums), sum(values) / len(values)
    if share in (0, 1):
        return None
    got = []
    for _ in range(draws):
        drawn = [sums[int(rng() * k)] for _ in range(k)]
        got.append(sum(x for x, _ in drawn) / sum(m for _, m in drawn))
    mean = sum(got) / draws
    return sum((x - mean) ** 2 for x in got) / draws / (share * (1 - share) / n)


def cluster_size(counts, share=1.0):
    """The average number of sampled tools in the body of a sampled tool, when each tool is drawn with probability `share` and
    the bodies hold `counts` tools: 1 for the tool itself and `share` of the others in its body."""
    return 1 + share * (sum(c * c for c in counts) / sum(counts) - 1)


def wilson(x, n, z=Z95):
    """(low, high) of the Wilson score interval for x successes in n."""
    if n <= 0:
        return None
    p = x / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def n_wilson(p, half, z=Z95, stop=100000):
    """The smallest n whose Wilson interval around a proportion p (x = p n, not rounded) has half-width <= half."""
    for n in range(2, stop + 1):
        hw = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
        if hw <= half:
            return n
    return None


def n_rectified(r, half, N=None, z=Z95):
    """The smallest simple random sample of human-coded units for a share corrected with model codes held for all N units
    (the difference estimator of worked_test.calibration_rows): variance (1 - n/N) S2 / n with S2 = r, the share of units on
    which model and human differ (the variance of the -1/0/1 difference, taking its mean as 0). N None: no finite-population
    correction."""
    n0 = z * z * r / (half * half)
    return math.ceil(n0 if N is None else n0 / (1 + n0 / N))


def n_positives(m, p, power=0.8, N=None):
    """The smallest simple random sample that holds at least m units of a category of prevalence p with probability `power`:
    from a large population, or from a frame of N units with round(p N) in the category (None when it has fewer than m).
    Taking m / p units instead holds them only about half of the time."""
    if N is None:
        chance = lambda n: 1 - binom_cdf(m - 1, n, p)  # noqa: E731
        low, high = m, 2 * math.ceil(m / p) + 50
        while chance(high) < power:
            high *= 2
    else:
        K = round(p * N)
        if K < m:
            return None
        chance = lambda n: sum(math.comb(K, k) * math.comb(N - K, n - k) for k in range(m, min(K, n) + 1)) / math.comb(N, n)  # noqa: E731
        low, high = m, N
    while low < high:
        mid = (low + high) // 2
        low, high = (low, mid) if chance(mid) >= power else (mid + 1, high)
    return low
