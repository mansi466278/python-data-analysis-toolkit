def clean_data(rows):
    cleaned = []

    for row in rows:
        row = {key.strip(): value.strip() for key, value in row.items()}

        # Skip incomplete records
        if not row.get("name") or not row.get("city"):
            continue

        # Normalize numeric fields
        try:
            row["age"] = int(row["age"])
            row["score"] = float(row["score"])
        except (ValueError, TypeError):
            continue

        cleaned.append(row)

    return cleaned
