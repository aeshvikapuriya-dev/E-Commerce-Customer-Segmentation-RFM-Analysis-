import pandas as pd

# Step 1: Create RFM
def create_rfm(df):
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    
    rfm = df.groupby('CustomerID').agg({
        'InvoiceDate': lambda x: (df['InvoiceDate'].max() - x.max()).days,
        'InvoiceNo': 'count',
        'TotalPrice': 'sum'
    })
    
    rfm.columns = ['Recency', 'Frequency', 'Monetary']

    # RFM scoring
    rfm['R'] = pd.qcut(rfm['Recency'], 4, labels=[4,3,2,1])
    rfm['F'] = pd.qcut(rfm['Frequency'], 4, labels=[1,2,3,4])
    rfm['M'] = pd.qcut(rfm['Monetary'], 4, labels=[1,2,3,4])

    rfm['RFM_Score'] = rfm[['R','F','M']].astype(int).sum(axis=1)

    return rfm


# ✅ Step 2: Add THIS BELOW create_rfm()
def segment_customers(rfm):
    def label(row):
        if row['RFM_Score'] >= 10:
            return "Premium"
        elif row['RFM_Score'] >= 7:
            return "Loyal"
        elif row['RFM_Score'] >= 5:
            return "Potential"
        else:
            return "At Risk"

    rfm['Segment'] = rfm.apply(label, axis=1)
    return rfm