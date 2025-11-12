from typing import Dict
import pandas as pd
import matplotlib.pyplot as plt


def load_data(path: str = "transactions.csv") -> pd.DataFrame:
    return pd.read_csv(path)


def categorize_transactions(df: pd.DataFrame) -> pd.Series:
    categories = {
        "Food": ["mcd", "restaurant", "cafe", "coffee", "burger", "pizza", "domino"],
        "Transport": ["uber", "lyft", "taxi", "bus", "train", "metro"],
        "Shopping": ["amazon", "flipkart", "mall", "store", "shop", "zara"],
        "Bills": ["bill", "electricity", "water", "internet", "gas", "rent"],
    }

    def match_category(desc: str) -> str:
        d = str(desc).lower()
        for cat, keys in categories.items():
            for k in keys:
                if k in d:
                    return cat
        return "Other"

    return df["Description"].apply(match_category)


def summarize_spending(df: pd.DataFrame, categories: pd.Series) -> Dict[str, float]:
    df2 = df.copy()
    df2["Category"] = categories
    # Amounts may be negative for spending; take absolute values for display
    df2["AbsAmount"] = df2["Amount"].astype(float).abs()
    totals = df2.groupby("Category")["AbsAmount"].sum().to_dict()
    return totals


def plot_spending(totals: Dict[str, float]) -> None:
    # Remove tiny or zero entries for clarity
    items = [(k, v) for k, v in totals.items() if v and v > 0]
    if not items:
        print("No spending data to plot.")
        return

    labels = [k for k, _ in items]
    sizes = [v for _, v in items]

    # Create a larger figure so the legend fits comfortably
    fig, ax = plt.subplots(figsize=(8, 6))

    # Draw pie without labels; use startangle for consistent layout
    pie_result = ax.pie(sizes, labels=None, startangle=90, wedgeprops=dict(width=0.5))
    wedges = pie_result[0]
    ax.axis("equal")

    # Build legend entries with amounts for clarity
    legend_labels = [f"{lbl}: ₹{amt:.2f}" for lbl, amt in zip(labels, sizes)]
    ax.legend(wedges, legend_labels, title="Categories", loc="center left", bbox_to_anchor=(1, 0.5))

    plt.title("Spending by Category")
    plt.tight_layout()
    plt.show()


def main() -> None:
    df = load_data()
    cats = categorize_transactions(df)
    totals = summarize_spending(df, cats)

    print("Total spending by category:")
    for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {cat}: ₹{amt:.2f}")

    plot_spending(totals)


if __name__ == "__main__":
    main()
