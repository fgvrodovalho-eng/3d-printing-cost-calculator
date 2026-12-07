"""Cost of one finished part; amounts share the caller's currency."""


def estimate(grams, waste_pct, price_kg, hours, watts, tariff, hourly, extras, margin):
    import math
    values = (grams, waste_pct, price_kg, hours, watts, tariff, hourly, extras, margin)
    if any(not math.isfinite(value) or value < 0 for value in values) or margin >= 100:
        raise ValueError("Use non-negative finite values and a margin below 100%.")
    costs = {
        "Filament with waste": grams * (1 + waste_pct / 100) * price_kg / 1000,
        "Electricity": hours * watts / 1000 * tariff,
        "Machine time": hours * hourly,
        "Other costs": extras,
    }
    return costs, sum(costs.values()) / (1 - margin / 100)
