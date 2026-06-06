import pandas as pd

# =========================
# LOAD DATA
# =========================

df = pd.read_csv("TG_ECET_2025_CUTOFFS.csv")

college_df = pd.read_csv("college_names.csv")

college_map = dict(
    zip(
        college_df["college"],
        college_df["college_name"]
    )
)

# =========================
# BRANCH GROUPS
# =========================

BRANCH_GROUPS = {

    "CSE_RELATED": [
        "CSE",
        "CME",
        "CSW",
        "CSG",
        "CSN",
        "CSI",
        "CSB",
        "CSC",
        "CSO",
        "CIC",
        "CSD",
        "CSA",
        "CSM",
        "AI",
        "AID",
        "AIM",
        "INF"
    ],

    "ECE_RELATED": [
        "ECE",
        "ECM",
        "ECI",
        "EIE",
        "ETE",
        "ETM",
        "EVL"
    ],

    "EEE_RELATED": [
        "EEE"
    ],

    "MECHANICAL_RELATED": [
        "MEC",
        "MCT",
        "AUT"
    ],

    "CIVIL_RELATED": [
        "CIV",
        "GEO"
    ],

    "CHEMICAL_RELATED": [
        "CHE"
    ],

    "MINING_RELATED": [
        "MIN"
    ],

    "METALLURGY_RELATED": [
        "MET"
    ],

    "BIOMEDICAL_RELATED": [
        "BME"
    ],

    "TEXTILE_RELATED": [
        "TEX"
    ],

    "PHARMACY_RELATED": [
        "PHM"
    ]
}


# =========================
# ELIGIBLE SEAT CATEGORIES
# =========================

def get_seat_categories(category, gender, region):

    seat_categories = set()

    categories = [category]

    if category != "OC":
        categories.append("OC")

    if gender.upper() == "F":
        genders = ["GEN", "GIRLS"]
    else:
        genders = ["GEN"]

    if region.upper() == "OU":
        regions = ["OU", "UR"]
    else:
        regions = ["UR"]

    for cat in categories:
        for gen in genders:
            for reg in regions:
                seat_categories.add(
                    f"{cat}_{gen}_{reg}"
                )

    return list(seat_categories)


# =========================
# CLASSIFICATION
# =========================

def classify(rank, cutoff):

    gap = cutoff - rank

    if gap <= 50:
        return "Dream"

    elif gap <= 300:
        return "Target"

    else:
        return "Safe"


# =========================
# PREDICTION ENGINE
# =========================

def predict(
    rank,
    category,
    gender,
    region,
    preferred_branches
):

    selected_branches = []

    for group in preferred_branches:

        selected_branches.extend(
            BRANCH_GROUPS.get(group, [])
        )

    selected_branches = list(
        set(selected_branches)
    )

    seat_categories = get_seat_categories(
        category,
        gender,
        region
    )

    filtered = df[
        (df["branch"].isin(selected_branches))
        &
        (
            df["seat_category"]
            .isin(seat_categories)
        )
    ].copy()

    eligible = filtered[
        filtered["closing_rank"] >= rank
    ].copy()

    if len(eligible) == 0:
        return pd.DataFrame()

    eligible = eligible.sort_values(
        "closing_rank"
    )

    eligible = eligible.drop_duplicates(
        subset=["college", "branch"],
        keep="first"
    )

    eligible["gap"] = (
        eligible["closing_rank"] - rank
    )

    eligible["prediction"] = (
        eligible["closing_rank"]
        .apply(
            lambda x:
            classify(rank, x)
        )
    )

    eligible["college_name"] = (
        eligible["college"]
        .map(college_map)
        .fillna(eligible["college"])
    )

    order = {
        "Dream": 1,
        "Target": 2,
        "Safe": 3
    }

    eligible["sort_order"] = (
        eligible["prediction"]
        .map(order)
    )

    eligible = eligible.sort_values(
        ["sort_order", "closing_rank"]
    )

    eligible = eligible.drop(
        columns=["sort_order"]
    )

    #eligible = eligible.head(150)

    return eligible


# =========================
# LOCAL TEST
# =========================

if __name__ == "__main__":

    result = predict(
        rank=101,
        category="EWS",
        gender="M",
        region="OU",
        preferred_branches=[
            "CSE_RELATED"
        ]
    )

    print(result.head(20))