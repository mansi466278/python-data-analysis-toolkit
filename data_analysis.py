from collections import Counter

def summary(rows):
    cities = Counter(row["city"] for row in rows)
    scores = [row["score"] for row in rows]

    return {
        "total_records": len(rows),
        "average_score": round(sum(scores) / len(scores), 2) if scores else 0,
        "top_city": cities.most_common(1)[0][0] if cities else "N/A",
        "unique_cities": len(cities)
    }
