"""Arlab Ar Use Case Recommender

Rule-based engine that recommends AR use cases from business needs

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 arlab_ar_use_case_recommender.py
"""

PROFILE = {'Marketing': 90, 'Training': 35, 'Retail': 44, 'Support': 42, 'Education': 85, 'Events': 61}  # attribute -> score out of 100
RULES = [('Marketing', 70, 'Improve marketing with one small daily action and review progress every week.'), ('Training', 70, 'Improve training with one small daily action and review progress every week.'), ('Retail', 70, 'Improve retail with one small daily action and review progress every week.'), ('Support', 70, 'Improve support with one small daily action and review progress every week.'), ('Education', 70, 'Improve education with one small daily action and review progress every week.'), ('Events', 70, 'Improve events with one small daily action and review progress every week.')]  # (attribute, threshold, recommendation when below threshold)


def evaluate(profile, rules):
    """Apply every rule; return (recommendations, strengths)."""
    recommendations, strengths = [], []
    for attribute, threshold, advice in rules:
        value = profile.get(attribute, 0)
        if value < threshold:
            recommendations.append((threshold - value, attribute, advice))
        else:
            strengths.append(attribute)
    recommendations.sort(reverse=True)  # biggest gap first
    return recommendations, strengths


def readiness_score(profile):
    return round(sum(profile.values()) / len(profile), 1)


def main():
    print("Arlab Ar Use Case Recommender")
    print("Profile (priority score, points):")
    for attribute, value in PROFILE.items():
        bar = "#" * (value // 5)
        print(f"  {attribute:<24} {value:>3}  {bar}")
    recommendations, strengths = evaluate(PROFILE, RULES)
    print("-" * 60)
    print(f"Overall readiness score: {readiness_score(PROFILE)}/100")
    print(f"Strengths: {', '.join(strengths) if strengths else 'none yet'}")
    print("Prioritised recommendations:")
    if recommendations:
        for gap, attribute, advice in recommendations:
            print(f"  - [{attribute}, gap {gap}] {advice}")
    else:
        print("  - Profile looks balanced; keep up the current routine.")


if __name__ == "__main__":
    main()
