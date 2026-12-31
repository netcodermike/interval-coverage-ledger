from math import isfinite


def bounds(interval):
    if (not isinstance(interval, list) or len(interval) != 2 or
            not all(type(value) is int or (type(value) is float and isfinite(value)) for value in interval) or
            interval[0] >= interval[1]):
        raise ValueError('An interval needs two finite endpoints in increasing order')
    return interval


def analyze(data):
    intervals = data['intervals']
    if not isinstance(intervals, list):
        raise ValueError('Expected an array of intervals')
    valid = [bounds(interval) for interval in intervals]
    window = bounds(data['window']) if 'window' in data else None
    if window is not None:
        low, high = window
        valid = [[max(start, low), min(end, high)] for start, end in valid if start < high and end > low]
    merged = []
    for start, end in sorted(valid):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start,end])
    gaps = [[a[1], b[0]] for a, b in zip(merged, merged[1:])]
    result = {'merged': merged, 'coverage': sum(b-a for a, b in merged), 'gaps': gaps}
    if window is not None:
        if not merged:
            gaps.append(window)
        else:
            if low < merged[0][0]:
                gaps.insert(0, [low, merged[0][0]])
            if merged[-1][1] < high:
                gaps.append([merged[-1][1], high])
        result['window'] = window
    return result

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
