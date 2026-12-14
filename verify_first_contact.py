import pandas as pd

df = pd.read_csv("outputs/corner_sequences.csv")

print("First-contact counts:")
print(df["first_contact"].value_counts(dropna=False))

print("\nFirst-contact event types:")
print(df["first_contact_event_type"].value_counts(dropna=False))

print("\nSample first-contact records:")
print(
    df[
        [
            "attacking_team",
            "first_contact",
            "first_contact_event_type",
            "first_contact_team",
            "first_contact_event_id",
        ]
    ].head(15).to_string(index=False)
)


print("\n--- Additional validation ---")

# Check unknown first-contact records
unknown = df[df["first_contact"] == "unknown"]

print("\nUnknown records:", len(unknown))

print(
    unknown[
        [
            "attacking_team",
            "first_contact",
            "first_contact_event_type",
            "first_contact_team",
            "first_contact_event_id",
        ]
    ].to_string(index=False)
)

# Check missing event details for classified records
classified = df[df["first_contact"].isin(["attack", "defence"])]

missing_details = classified[
    classified[
        [
            "first_contact_event_type",
            "first_contact_team",
            "first_contact_event_id",
        ]
    ].isna().any(axis=1)
    |
    (
        classified[
            [
                "first_contact_event_type",
                "first_contact_team",
                "first_contact_event_id",
            ]
        ].astype(str).eq("").any(axis=1)
    )
]

print("\nClassified records missing event details:", len(missing_details))

# Verify the attacking and defending classifications
incorrect = classified[
    (
        (classified["first_contact"] == "attack")
        & (classified["first_contact_team"] != classified["attacking_team"])
    )
    |
    (
        (classified["first_contact"] == "defence")
        & (classified["first_contact_team"] == classified["attacking_team"])
    )
]

print("\nPotential team-classification inconsistencies:", len(incorrect))


print("\n--- Inconsistency breakdown by event type ---")

print(
    incorrect["first_contact_event_type"]
    .value_counts(dropna=False)
)

print("\n--- Inconsistent records ---")

print(
    incorrect[
        [
            "attacking_team",
            "first_contact",
            "first_contact_event_type",
            "first_contact_team",
            "first_contact_event_id",
        ]
    ].to_string(index=False)
)
