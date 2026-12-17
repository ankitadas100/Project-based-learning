
import pandas as pd


df = pd.read_csv("Dataset/teams_clean.csv")

print("=" * 60)
print("       CRICKET MATCH RESULTS - DATA ANALYSIS")
print("=" * 60)



print("\nQ1. TOP 10 BATSMEN")

result = df.groupby("Player")["R"].sum()
print(result.sort_values(ascending=False).head(10))



print("\nQ2. TOP 10 PLAYERS BY STRIKE RATE")

result = df.groupby("Player").agg(
    Runs=("R", "sum"),
    Balls=("B", "sum")
)

result = result[result["Balls"] >= 50]
result["Strike_Rate"] = result["Runs"] / result["Balls"] * 100

print(result.sort_values(
    "Strike_Rate", ascending=False
).head(10))




print("\nQ3. MOST FOURS AND SIXES")

result = df.groupby("Player").agg(
    Fours=("4s", "sum"),
    Sixes=("6s", "sum")
)

print("Most fours:")
print(result["Fours"].idxmax(), result["Fours"].max())

print("Most sixes:")
print(result["Sixes"].idxmax(), result["Sixes"].max())



df["Match_ID"] = df.apply(
    lambda x: (
        x["Date"],
        *sorted([x["Team"], x["Vs"]])
    ),
    axis=1
)




print("\nQ4. TEAM WITH MOST WINS")

matches = df.drop_duplicates(
    subset=["Match_ID", "Team"]
)

wins = matches[matches["Win"] == 1]

result = wins.groupby("Team").size()

print(result.sort_values(ascending=False).head(10))



print("\nQ5. HIGHEST RUN SCORER IN EACH MATCH")

result = df.loc[
    df.groupby("Match_ID")["R"].idxmax(),
    ["Date", "Player", "Team", "Vs", "R"]
]

print(result.to_string(index=False))




print("\nQ6. BATTING FIRST VS CHASING")

innings = df.groupby(
    ["Match_ID", "Team", "Chase"]
).agg(
    Team_Runs=("R", "sum"),
    Win=("Win", "max")
).reset_index()

summary = innings.groupby("Chase").agg(
    Average_Runs=("Team_Runs", "mean"),
    Total_Wins=("Win", "sum"),
    Total_Innings=("Win", "count")
)

summary["Win_Percentage"] = (
    summary["Total_Wins"] / summary["Total_Innings"] * 100
)

summary.index = summary.index.map({
    0: "Batting First",
    1: "Chasing"
})

print(summary)




print("\nQ7. TOP 10 BOWLERS")

if all(col in df.columns for col in
       ["Bowler", "Wickets", "Runs_Conceded", "Overs"]):

    bowlers = df.groupby("Bowler").agg(
        Wickets=("Wickets", "sum"),
        Runs=("Runs_Conceded", "sum"),
        Overs=("Overs", "sum")
    )

    bowlers["Economy"] = bowlers["Runs"] / bowlers["Overs"]

    print(bowlers.sort_values(
        "Wickets", ascending=False
    ).head(10))

else:
    print("Cannot calculate: Bowling data is not available.")



print("\nQ8. MOST RUNS THROUGH BOUNDARIES")

result = df.groupby("Player").agg(
    Runs=("R", "sum"),
    Balls=("B", "sum"),
    Fours=("4s", "sum"),
    Sixes=("6s", "sum")
)

result["Boundary_Runs"] = (
    result["Fours"] * 4 + result["Sixes"] * 6
)

result["Strike_Rate"] = (
    result["Runs"] / result["Balls"] * 100
)

print(result.sort_values(
    "Boundary_Runs", ascending=False
).head(10))




print("\nQ9. TOP 20 PLAYER PERFORMANCE SCORE")

result = df.groupby("Player").agg(
    Runs=("R", "sum"),
    Balls=("B", "sum"),
    Fours=("4s", "sum"),
    Sixes=("6s", "sum")
).reset_index()

result["Strike_Rate"] = (
    result["Runs"] / result["Balls"] * 100
)

columns = ["Runs", "Strike_Rate", "Fours", "Sixes", "Balls"]

for col in columns:
    minimum = result[col].min()
    maximum = result[col].max()

    if maximum == minimum:
        result[col + "_N"] = 0
    else:
        result[col + "_N"] = (
            (result[col] - minimum) / (maximum - minimum)
        )

result["Performance_Score"] = 100 * (
    0.35 * result["Runs_N"] +
    0.25 * result["Strike_Rate_N"] +
    0.15 * result["Fours_N"] +
    0.10 * result["Sixes_N"] +
    0.15 * result["Balls_N"]
)

print(result.sort_values(
    "Performance_Score", ascending=False
)[["Player", "Performance_Score"]].head(20))



print("\nQ10. TOP 10 ALL-ROUND PERFORMERS")

if all(col in df.columns for col in
       ["Bowler", "Wickets", "Runs_Conceded", "Overs"]):

    print("Bowling data available. All-round analysis can be performed.")
else:
    print("Cannot calculate: Bowling data is not available.")
    print("A separate bowling dataset is required.")




print("\n" + "=" * 60)
print("          ALL CRICKET QUESTIONS COMPLETED")
print("=" * 60)
