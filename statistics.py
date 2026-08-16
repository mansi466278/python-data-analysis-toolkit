def mean(values):
    return sum(values) / len(values) if values else 0

def median(values):
    if not values:
        return 0

    ordered = sorted(values)
    n = len(ordered)
    mid = n // 2

    if n % 2:
        return ordered[mid]

    return (ordered[mid - 1] + ordered[mid]) / 2

def minimum(values):
    return min(values) if values else 0

def maximum(values):
    return max(values) if values else 0

def numeric_statistics(rows):
    result = {}

    for column in ("age", "score"):
        values = [float(row[column]) for row in rows]

        result[column] = {
            "mean": round(mean(values), 2),
            "median": round(median(values), 2),
            "minimum": minimum(values),
            "maximum": maximum(values)
        }

    return result
