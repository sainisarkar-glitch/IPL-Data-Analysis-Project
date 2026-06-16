"""
IPL Data Analysis Project
GitHub-ready sports analytics project using Pandas, Matplotlib, and Seaborn.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

MATCHES_PATH = "data/matches.csv"
DELIVERIES_PATH = "data/deliveries.csv"
OUTPUT_DIR = "outputs"


def load_data():
    matches = pd.read_csv(MATCHES_PATH)
    deliveries = pd.read_csv(DELIVERIES_PATH)
    return matches, deliveries


def clean_data(matches, deliveries):
    matches = matches.copy()
    deliveries = deliveries.copy()
    matches["date"] = pd.to_datetime(matches["date"])
    matches = matches.drop_duplicates()
    deliveries = deliveries.drop_duplicates()
    matches = matches.fillna({"winner": "No Result", "player_of_match": "Unknown"})
    deliveries = deliveries.fillna({"wicket_kind": "No Wicket"})
    return matches, deliveries


def save_horizontal_bar(series, title, xlabel, ylabel, filename):
    plt.figure(figsize=(10, 6))
    plt.barh(series.index, series.values)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()


def create_charts(matches, deliveries):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    team_wins = matches["winner"].value_counts().head(10)
    save_horizontal_bar(
        team_wins,
        "Top IPL Teams by Wins",
        "Number of Wins",
        "Team",
        f"{OUTPUT_DIR}/top_teams_by_wins.png"
    )

    batter_runs = deliveries.groupby("batter")["batsman_runs"].sum().sort_values(ascending=False).head(10)
    save_horizontal_bar(
        batter_runs,
        "Top Batters by Runs",
        "Runs",
        "Batter",
        f"{OUTPUT_DIR}/top_batters_by_runs.png"
    )

    wicket_types = ["bowled", "caught", "lbw", "stumped", "hit wicket", "caught and bowled"]
    wickets_df = deliveries[deliveries["wicket_kind"].isin(wicket_types)]
    wickets = wickets_df.groupby("bowler")["is_wicket"].sum().sort_values(ascending=False).head(10)
    save_horizontal_bar(
        wickets,
        "Top Bowlers by Wickets",
        "Wickets",
        "Bowler",
        f"{OUTPUT_DIR}/top_bowlers_by_wickets.png"
    )

    toss_decision = matches["toss_decision"].value_counts()
    plt.figure(figsize=(7, 5))
    plt.bar(toss_decision.index, toss_decision.values)
    plt.title("Toss Decision Distribution")
    plt.xlabel("Toss Decision")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/toss_decision_distribution.png")
    plt.close()


def main():
    matches, deliveries = load_data()
    matches, deliveries = clean_data(matches, deliveries)

    print("\nTop teams by wins:")
    print(matches["winner"].value_counts().head(10))

    print("\nTop batters by runs:")
    print(deliveries.groupby("batter")["batsman_runs"].sum().sort_values(ascending=False).head(10))

    wicket_types = ["bowled", "caught", "lbw", "stumped", "hit wicket", "caught and bowled"]
    wickets_df = deliveries[deliveries["wicket_kind"].isin(wicket_types)]
    print("\nTop bowlers by wickets:")
    print(wickets_df.groupby("bowler")["is_wicket"].sum().sort_values(ascending=False).head(10))

    toss_match_win = matches[matches["toss_winner"] == matches["winner"]]
    toss_win_percentage = round((len(toss_match_win) / len(matches)) * 100, 2)
    print(f"\nToss winner also won the match in {toss_win_percentage}% matches.")

    create_charts(matches, deliveries)
    print("\nCharts saved in outputs folder.")


if __name__ == "__main__":
    main()
