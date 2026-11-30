import pandas as pd


# REVIEW usa-state-additions.csv
df_usa_state_additions = pd.read_csv("dataset/usa-state-additions.csv")

# .info()
df_usa_state_additions["State"] = df_usa_state_additions["State"].astype("string")

# printing
earliest_states = df_usa_state_additions.sort_values(by="DateOfAddition").head()
print(f"\n====> EARLIEST STATES\n{earliest_states}\n")

latest_states = df_usa_state_additions.sort_values(by="DateOfAddition", ascending=False).head().sort_values(by="DateOfAddition", ascending=True)
print(f"====> LATEST STATES\n{latest_states}\n")


# CREATE usa-state-additions-regional.csv
df_usa_state_additions_regional = pd.DataFrame(columns=[
    "StateRegion",
    "DatesOfAddition"
]).astype({
    "StateRegion": "string",
    "DatesOfAddition": "string"
})

regions = {
    "East Coast north": ["Maine", "Vermont", "New Hampshire", "Massachusetts", "Connecticut", "Rhode Island", "New York", "Pennsylvania", "New Jersey", "Maryland", "Delaware", "Virginia", "West Virginia"],
    "East Coast south": ["North Carolina", "South Carolina", "Georgia"],
    "Great Lakes": ["Wisconsin", "Illinois", "Michigan", "Indiana", "Ohio"],
    "Gulf Coast": ["Texas", "Louisiana", "Mississippi", "Alabama", "Florida"],
    "West Coast": ["Washington", "Oregon", "California"],
    "ungrouped": ["Alaska", "Arizona", "Arkansas", "Colorado", "Hawaii", "Idaho", "Iowa", "Kansas", "Kentucky", "Minnesota", "Missouri", "Montana", "Nebraska", "Nevada", "New Mexico", "North Dakota", "Oklahoma", "South Dakota", "Tennessee", "Utah", "Wyoming"]
}

for region in regions:

    earliest_regional_state_date = df_usa_state_additions[df_usa_state_additions["State"].isin(regions[region])]["DateOfAddition"].min()
    latest_regional_state_date = df_usa_state_additions[df_usa_state_additions["State"].isin(regions[region])]["DateOfAddition"].max()

    df_usa_state_additions_regional.loc[len(df_usa_state_additions_regional)] = {
        "StateRegion": region,
        "DatesOfAddition": f"{earliest_regional_state_date}-{latest_regional_state_date}"
    }

df_usa_state_additions_regional.to_csv("dataset/usa-state-additions-regional.csv", index=False)

# REVIEW usa-state-additions-regional.csv
# ...