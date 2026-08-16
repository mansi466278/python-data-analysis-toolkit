def score_distribution(rows):
    """Return simple score buckets suitable for plotting or reporting."""
    buckets = {
        "0-49": 0,
        "50-69": 0,
        "70-84": 0,
        "85-100": 0
    }

    for row in rows:
        score = float(row["score"])

        if score < 50:
            buckets["0-49"] += 1
        elif score < 70:
            buckets["50-69"] += 1
        elif score < 85:
            buckets["70-84"] += 1
        else:
            buckets["85-100"] += 1

    return buckets
