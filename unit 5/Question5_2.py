# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
def main():
    data = {
        "Name": [f"Student{i:02d}" for i in range(1, 21)],
        "Python": [78, 85, 92, 67, 74, 88, 95, 56, 81, 69, 73, 90, 62, 84, 77, 93, 58, 86, 71, 80],
        "Maths":  [82, 79, 89, 70, 76, 91, 94, 60, 83, 72, 75, 88, 65, 86, 78, 96, 59, 84, 74, 81],
        "English":[75, 88, 91, 72, 80, 85, 97, 63, 79, 74, 77, 92, 68, 82, 81, 94, 61, 89, 76, 83],
        "Science":[80, 83, 90, 68, 78, 87, 96, 58, 85, 71, 79, 89, 64, 88, 75, 95, 60, 82, 73, 84],
        "Computer":[88, 90, 94, 75, 82, 92, 98, 65, 87, 77, 81, 95, 70, 91, 84, 97, 63, 89, 79, 86],
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "Maths", "English", "Science", "Computer"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = pd.cut(df["Percentage"], bins=[-1, 39, 59, 74, 89, 101], labels=["F", "D", "C", "B", "A"])
    averages = df[subjects].mean()
    print("STUDENT PERFORMANCE SUMMARY\n", df.to_string(index=False))
    print("\nSubject averages:\n", averages.round(2))
    print("\nGrade distribution:\n", df["Grade"].value_counts().sort_index())
    # Chart 1: subject average bar chart.
    fig, ax = plt.subplots(figsize=(9, 5)); bars = ax.bar(subjects, averages.values, label="Average marks")
    ax.bar_label(bars, fmt="%.1f"); ax.set_title("Average Marks by Subject"); ax.set_ylabel("Average marks"); ax.grid(axis="y", alpha=0.3); ax.legend(); fig.tight_layout(); fig.savefig(BASE / "subject_averages.png", dpi=300); plt.close(fig)
    # Chart 2: grade distribution pie chart, with the largest slice exploded.
    counts = df["Grade"].value_counts().sort_index(); explode = [0.1 if count == counts.max() else 0 for count in counts]
    fig, ax = plt.subplots(figsize=(7, 6)); ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode, startangle=90); ax.set_title("Grade Distribution"); ax.legend(counts.index, title="Grade"); fig.tight_layout(); fig.savefig(BASE / "grade_distribution.png", dpi=300); plt.close(fig)
    # Chart 3: overall percentage histogram.
    fig, ax = plt.subplots(figsize=(9, 5)); ax.hist(df["Percentage"], bins=7, edgecolor="black", label="Students"); ax.set_title("Distribution of Overall Percentages"); ax.set_xlabel("Percentage"); ax.set_ylabel("Number of students"); ax.grid(axis="y", alpha=0.3); ax.legend(); fig.tight_layout(); fig.savefig(BASE / "percentage_histogram.png", dpi=300); plt.close(fig)
    print("\nSaved subject_averages.png, grade_distribution.png and percentage_histogram.png")
if __name__ == "__main__": main()
