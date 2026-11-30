import pandas as pd


# REVIEW usa-state-additions.csv
df_usa_state_additions = pd.read_csv("dataset/usa-state-additions.csv")

earliest_states = df_usa_state_additions.sort_values(by="DateOfAddition").head()
print(f"\n====> EARLIEST STATES\n{earliest_states}")

latest_states = df_usa_state_additions.sort_values(by="DateOfAddition", ascending=False).head().sort_values(by="DateOfAddition", ascending=True)
print(f"\n====> LATEST STATES\n{latest_states}")


# CREATE usa-state-additions-regional.csv
# ...

# REVIEW usa-state-additions-regional.csv
# ...