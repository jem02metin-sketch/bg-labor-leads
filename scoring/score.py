"""
Pure functions for scoring labor-market candidates.
Matches against shortage occupations and weights by proximity to vacancy clusters.
"""

# Shortage occupations (Bulgarian + English keywords)
SHORTAGE_KEYWORDS = {
    "pedagogy", "teacher", "учител", "педагог", "преподавател",
    "economics", "economist", "икономист", "финанси",
    "social activities", "social", "социални", "социален",
    "healthcare", "nurse", "doctor", "медицин", "здрав", "медицинска", "сестра",
    "construction", "строител", "строителство",
    "drivers", "driver", "шофьор", "водач",
    "it", "software", "programmer", "програмист", "ит", "информационни"
}

# Example vacancy clusters with proximity weights (higher = stronger demand)
VACANCY_CLUSTERS = {
    "sofia": 1.0,
    "plovdiv": 0.85,
    "varna": 0.75,
    "burgas": 0.65,
    "stara zagora": 0.55,
    "ruse": 0.5,
}

def score_candidate(candidate_dict: dict) -> tuple[str, str]:
    """
    Score a candidate dictionary.
    Returns ("green" | "yellow" | "red", one-line reason).
    """
    trade = str(candidate_dict.get("trade") or "").lower()
    city = str(candidate_dict.get("city") or "").lower()
    region = str(candidate_dict.get("region") or "").lower()
    experience = int(candidate_dict.get("experience_years") or 0)

    is_shortage = any(kw in trade for kw in SHORTAGE_KEYWORDS)

    proximity = 0.0
    for cluster, weight in VACANCY_CLUSTERS.items():
        if cluster in city or cluster in region:
            proximity = max(proximity, weight)

    if is_shortage and proximity >= 0.7 and experience >= 2:
        return "green", "Shortage occupation near high-demand cluster with solid experience"
    if is_shortage and (proximity >= 0.5 or experience >= 1):
        return "yellow", "Shortage occupation with moderate proximity or experience"
    return "red", "Not priority shortage occupation or insufficient proximity/experience"
