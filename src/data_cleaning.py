def clean_data(df):
    df.dropna(inplace=True)
    df = df[df['Quantity'] > 0]
    return df