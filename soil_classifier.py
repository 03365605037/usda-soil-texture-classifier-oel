"""Educational USDA soil textural-class rules and input validation."""

from math import isfinite


def classify_soil(sand: float, silt: float, clay: float) -> str:
    """Return a USDA textural class for sand, silt, and clay percentages.

    Inputs must be finite percentages that sum to 100 within 0.01 percentage
    point. The rules are an educational approximation; confirm boundary cases
    with the USDA-NRCS calculator.
    """
    values = (sand, silt, clay)
    if any(not isfinite(value) for value in values):
        raise ValueError("Each percentage must be a finite number.")
    if any(value < 0 or value > 100 for value in values):
        raise ValueError("Each percentage must be between 0 and 100.")
    if abs(sum(values) - 100) > 0.01:
        raise ValueError("Sand, silt, and clay must add up to 100%.")

    if sand >= 85 and clay < 10 and silt + 1.5 * clay < 15:
        return "Sand"
    if sand >= 70 and clay < 15 and silt + 1.5 * clay >= 15 and silt + 2 * clay < 30:
        return "Loamy sand"

    if clay >= 40:
        if silt >= 40:
            return "Silty clay"
        if sand >= 45:
            return "Sandy clay"
        return "Clay"
    if clay >= 35 and sand >= 45:
        return "Sandy clay"
    if clay >= 27:
        if silt >= 40:
            return "Silty clay loam"
        if sand >= 45:
            return "Sandy clay loam"
        return "Clay loam"

    if silt >= 80 and clay < 12:
        return "Silt"
    if clay < 7 and 43 <= sand <= 52:
        return "Sandy loam"
    if silt >= 50 and clay < 27:
        return "Silt loam"
    if 20 <= clay < 27 and sand >= 45 and silt <= 28:
        return "Sandy clay loam"
    if 7 <= clay < 27 and 28 <= silt < 50 and sand <= 52:
        return "Loam"
    if sand > 52 and clay < 20 and silt + 2 * clay >= 30:
        return "Sandy loam"

    if sand >= 70 and clay < 15 and silt + 1.5 * clay >= 15 and silt + 2 * clay < 30:
        return "Loamy sand"
    return "Loam"
