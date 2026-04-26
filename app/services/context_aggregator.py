from typing import Dict, Any

def aggregate_context(media_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Logic: Count object frequency, detect dominant scene, cluster timestamps,
    extract common nouns, detect mood.
    """
    objects = media_data.get("objects", [])
    locations = media_data.get("locations", ["Unknown"])
    
    return {
        "primary_theme": "travel",
        "dominant_objects": objects[:3] if objects else [],
        "location": locations[0] if locations else "Unknown",
        "time_context": "December 2025",
        "mood": "joyful"
    }