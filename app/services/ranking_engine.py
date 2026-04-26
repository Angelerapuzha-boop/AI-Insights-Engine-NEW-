def calculate_confidence(
    theme_strength: float, 
    object_consistency: float, 
    metadata_clarity: float, 
    llm_relevance: float
) -> float:
    """Calculates ranking confidence and normalizes to 0-1."""
    confidence = (0.4 * theme_strength) + \
                 (0.2 * object_consistency) + \
                 (0.2 * metadata_clarity) + \
                 (0.2 * llm_relevance)
    return max(0.0, min(confidence, 1.0))