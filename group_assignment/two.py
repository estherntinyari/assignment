def get_grade(score):
    """Returns letter grade based on score boundaries."""
    if score >= 90: return 'A'
    elif score >= 80: return 'B'
    elif score >= 70: return 'C'
    elif score >= 60: return 'D'
    else: return 'F'

def collect_scores(n):
    """Collects and validates n integer scores from the user."""
    scores_list = []
    for i in range(n):
        while True:
            s = int(input(f"Enter score for student {i+1} (0-100): "))
            if 0 <= s <= 100:
                scores_list.append(s)
                break
            print("Invalid mark. Enter a value between 0 and 100.")
    return scores_list

def generate_report(scores):
    """Calculates high, low, mean, and pass count as a dictionary."""
    stats = {
        "Highest": max(scores),
        "Lowest": min(scores),
        "Average": sum(scores) / len(scores),
        "Pass_Count": len([s for s in scores if s >= 50])
    }
    return stats


num_students = int(input("How many students are there? "))
all_scores = collect_scores(num_students)
report = generate_report(all_scores)

print(f"\n--- Class Report ---")
print(f"Highest Score: {report['Highest']}")
print(f"Lowest Score:  {report['Lowest']}")
print(f"Mean Average:  {report['Average']:.2f}")
print(f"Students Passed: {report['Pass_Count']} out of {num_students}")