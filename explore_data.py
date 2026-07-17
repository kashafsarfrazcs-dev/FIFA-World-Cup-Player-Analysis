import pandas as pd

# ============================================
# FIFA WORLD CUP PLAYER PERFORMANCE ANALYSIS
# ============================================

# Load dataset
df = pd.read_csv(
    "data/fifa_world_cup_2026_player_performance.csv"
)


# ============================================
# 1. BASIC DATASET OVERVIEW
# ============================================

print("=" * 60)
print("FIFA WORLD CUP PLAYER PERFORMANCE ANALYSIS")
print("=" * 60)

print("\nDATASET SHAPE")
print("-" * 60)
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")


# ============================================
# 2. FIRST FIVE ROWS
# ============================================

print("\nFIRST FIVE ROWS")
print("-" * 60)
print(df.head())


# ============================================
# 3. ALL COLUMN NAMES
# ============================================

print("\nALL COLUMNS")
print("-" * 60)

for column in df.columns:
    print(column)


# ============================================
# 4. DATASET INFORMATION
# ============================================

print("\nDATASET INFORMATION")
print("-" * 60)

df.info()


# ============================================
# 5. STATISTICAL SUMMARY
# ============================================

print("\nSTATISTICAL SUMMARY")
print("-" * 60)

print(df.describe())


# ============================================
# 6. MISSING VALUES
# ============================================

print("\nMISSING VALUES")
print("-" * 60)

missing_values = df.isnull().sum()

print(
    missing_values[
        missing_values > 0
    ]
)


# ============================================
# 7. DUPLICATE ROWS
# ============================================

print("\nDUPLICATE ROWS")
print("-" * 60)

print(
    f"Number of duplicate rows: {df.duplicated().sum()}"
)


# ============================================
# 8. UNIQUE VALUES
# ============================================

print("\nUNIQUE VALUES")
print("-" * 60)

print(
    f"Unique Players: {df['player_id'].nunique()}"
)

print(
    f"Unique Teams: {df['team'].nunique()}"
)

print(
    f"Unique Positions: {df['position'].nunique()}"
)