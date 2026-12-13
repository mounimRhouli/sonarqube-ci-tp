def summarize_sales(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["positive_count"] = sum(1 for value in values if value > 0)
    result["negative_count"] = sum(1 for value in values if value < 0)
    result["zero_count"] = sum(1 for value in values if value == 0)
    result["has_positive"] = result["positive_count"] > 0
    result["has_negative"] = result["negative_count"] > 0
    result["is_empty"] = result["count"] == 0
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    result["rounded_minimum"] = round(result["minimum"], 2)
    result["rounded_maximum"] = round(result["maximum"], 2)
    result["rounded_range"] = round(result["range"], 2)
    result["label"] = "empty" if result["is_empty"] else "filled"
    result["summary"] = (
        f"{result['label']}: count={result['count']}, "
        f"total={result['rounded_total']:.2f}, "
        f"average={result['rounded_average']:.2f}"
    )
    return result


def summarize_purchases(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["positive_count"] = sum(1 for value in values if value > 0)
    result["negative_count"] = sum(1 for value in values if value < 0)
    result["zero_count"] = sum(1 for value in values if value == 0)
    result["has_positive"] = result["positive_count"] > 0
    result["has_negative"] = result["negative_count"] > 0
    result["is_empty"] = result["count"] == 0
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    result["rounded_minimum"] = round(result["minimum"], 2)
    result["rounded_maximum"] = round(result["maximum"], 2)
    result["rounded_range"] = round(result["range"], 2)
    result["label"] = "empty" if result["is_empty"] else "filled"
    result["summary"] = (
        f"{result['label']}: count={result['count']}, "
        f"total={result['rounded_total']:.2f}, "
        f"average={result['rounded_average']:.2f}"
    )
    return result
