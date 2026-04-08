import pandas as pd

def transform_data(df):

    # ========================
    # 1. REMOVE DUPLICATES
    # ========================
    df = df.drop_duplicates()

    # ========================
    # 2. HANDLE NULL VALUES
    # ========================
    df = df.dropna()

    # ========================
    # 3. CLEAN COLUMN NAMES
    # ========================
    df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_",regex=False
                                                                )

    # ========================
    # 4. CLEAN UNIT PRICE
    # ========================
    df['unit_price'] = df['unit_price'].astype(str)
    df['unit_price'] = df['unit_price'].str.replace('$', '', regex=False).str.strip()
    df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce')

    # ========================
    # 5. CLEAN QUANTITY
    # ========================
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')

    # ========================
    # 6. CREATE TOTAL AMOUNT
    # ========================
    df['total_amt'] = df['unit_price'] * df['quantity']

    # ========================
    # 7. DATE FORMATTING
    # ========================
    df['date'] = pd.to_datetime(df['date'],format='%m/%d/%y', errors='coerce')

    # ========================
    # 8. TIME FORMATTING
    # ========================
    df['time'] = pd.to_datetime(df['time'], format='%H:%M:%S', errors='coerce').dt.time

    # ========================
    # 9. CREATE NEW FEATURES
    # ========================
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day

    # ========================
    # 10. HANDLE NEGATIVE VALUES (if any)
    # ========================
    df = df[df['unit_price'] > 0]
    df = df[df['quantity'] > 0]

    # ========================
    # 11. FINAL CLEANUP
    # ========================
    df = df.dropna()

    return df