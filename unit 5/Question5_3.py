# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 5
# Question: 5.3 - Executive Business Analytics Dashboard

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
BASE = Path(__file__).parent
def main():
    df = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "Revenue": [120000, 128000, 135000, 132000, 145000, 151000, 158000, 162000, 155000, 171000, 180000, 195000],
        "Expenses": [82000, 85000, 88000, 90000, 94000, 97000, 101000, 103000, 99000, 108000, 112000, 118000],
        "Ad_Spend": [9000, 9500, 11000, 10000, 12000, 12500, 13000, 13500, 12800, 14500, 15000, 16500],
    })
    df["Profit"] = df["Revenue"] - df["Expenses"]
    categories = pd.Series({"Electronics": 420000, "Clothing": 310000, "Home": 260000, "Books": 180000})
    order_values = pd.Series([450, 620, 780, 520, 910, 1100, 670, 840, 590, 1250, 730, 980, 560, 690, 870, 1020, 480, 760, 1150, 640, 890, 710, 990, 550])
    print("12-MONTH BUSINESS DATA\n", df.to_string(index=False))
    print("\nAnnual revenue:", df["Revenue"].sum(), "| Annual expenses:", df["Expenses"].sum(), "| Annual profit:", df["Profit"].sum())
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    axes[0, 0].plot(df["Month"], df["Revenue"], marker="o", label="Revenue"); axes[0, 0].plot(df["Month"], df["Expenses"], marker="s", label="Expenses"); axes[0, 0].set_title("Monthly Revenue vs Expenses"); axes[0, 0].set_ylabel("Amount (Rs.)"); axes[0, 0].legend(); axes[0, 0].grid(True, alpha=0.3)
    axes[0, 1].scatter(df["Ad_Spend"], df["Profit"], label="Monthly data"); axes[0, 1].set_title("Advertising Spend vs Profit"); axes[0, 1].set_xlabel("Ad spend (Rs.)"); axes[0, 1].set_ylabel("Profit (Rs.)"); axes[0, 1].legend(); axes[0, 1].grid(True, alpha=0.3)
    axes[1, 0].bar(categories.index, categories.values, label="Category sales"); axes[1, 0].set_title("Category-wise Sales"); axes[1, 0].set_ylabel("Sales (Rs.)"); axes[1, 0].tick_params(axis="x", rotation=15); axes[1, 0].legend(); axes[1, 0].grid(axis="y", alpha=0.3)
    axes[1, 1].hist(order_values, bins=8, edgecolor="black", label="Orders"); axes[1, 1].set_title("Order Value Distribution"); axes[1, 1].set_xlabel("Order value (Rs.)"); axes[1, 1].set_ylabel("Frequency"); axes[1, 1].legend(); axes[1, 1].grid(axis="y", alpha=0.3)
    fig.suptitle("Executive Business Analytics Dashboard", fontsize=16); fig.tight_layout(rect=[0, 0, 1, 0.96]); fig.savefig(BASE / "dashboard.png", dpi=300); plt.close(fig)
    print("\nSaved dashboard.png")
if __name__ == "__main__": main()
