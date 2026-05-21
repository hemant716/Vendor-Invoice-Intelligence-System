'''
import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

def load_invoice_data():
    conn=sqlite3.connect(r"W:\eng project\data science\invoice-intelligence\data\inventory.db")
    
    query= """ 
    WITH purchase_agg AS (
    SELECT
        p.PONumber,
        COUNT(DISTINCT p.Brand) AS total_brands,
        SUM(p.Quantity) AS total_item_quantity,
        SUM(p.Dollars) AS total_item_dollars,
        AVG(julianday(p.ReceivingDate) - julianday(p.PODate)) AS avg_receiving_delay
    FROM purchases p
    GROUP BY p.PONumber
)
    

SELECT
    v1.PONumber,
    v1.Quantity AS invoice_quantity,
    v1.Dollars AS invoice_dollars,
    v1.Freight,

    (julianday(v1.InvoiceDate) - julianday(v1.PODate)) 
        AS days_po_to_invoice,

    (julianday(v1.PayDate) - julianday(v1.InvoiceDate)) 
        AS days_to_pay,

    pa.total_brands,
    pa.total_item_quantity,
    pa.total_item_dollars,
    pa.avg_receiving_delay

FROM vendor_invoice v1

LEFT JOIN purchase_agg pa
    ON v1.PONumber = pa.PONumber

    
    """

    df=pd.read_sql_query(query,conn)
    conn.close()
    return df


def create_invoice_risk_label(row):
    if abs(row["invoice_dollars"] - row["total_item_dollars"])>5:
        return 1
    if row["avg_receiving_delay"] >10 :
        return 1
    return 0


def apply_labels(df):
    df["flag invoice"]= df.apply(create_invoice_risk_label,axis=1)
    return df


def split_data(df,features,target):
    X=df[features]
    y=df[target]

    return train_test_split(
        X,y,test_size=2,random_state=42
    )


def scale_features(X_train,X_test,scalar_path):
    scalar=StandardScaler()
    X_train_scaled= scalar.fit_transform(X_train)
    X_test_scaled=scalar.transform(X_test)

    joblib.dump(scalar,'models/scalar.pkl')
    return X_train_scaled,X_test_scaled

'''
import pandas as pd
import sqlite3
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
#db_path = "W:\eng project\data science\invoice-intelligence\data\inventory.db"
db_path = "W://Eng project/Data science/Invoice-intelligence/Data/inventory.db"
def load_invoice_data(db_path):
    conn=sqlite3.connect(db_path)

    query = """
        with purchase_agg_df as(
        select
        p.PONumber,
        count(distinct p.Brand) as total_brands,
        sum(p.Quantity) as total_item_quantity,
        sum(p.Dollars) as total_item_dollars,
        avg(julianday(p.ReceivingDate) - julianday(p.PODate)) as avg_receiving_delay
        from purchases p
        group by p.PONumber
        )
        select
        vi.Quantity as invoice_quantity,
        vi.Dollars as invoice_dollars,
        vi.Freight,
        (julianday(vi.InvoiceDate) - julianday(vi.PODate)) as days_po_to_invoice,
        (julianday(vi.PayDate) - julianday(vi.InvoiceDate)) as days_to_pay,
        pa.total_brands,
        pa.total_item_quantity,
        pa.total_item_dollars,
        pa.avg_receiving_delay
        from vendor_invoice vi
        left join purchase_agg_df pa
        on vi.PONumber = pa.PONumber
        """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def create_invoice_risk_label(row):
    if abs(row["invoice_dollars"] - row["total_item_dollars"]) > 5:
        return 1
    if row["avg_receiving_delay"] > 10:
        return 1

    return 0

def apply_labels(df):
    df["flag_invoice"] = df.apply(create_invoice_risk_label, axis=1)
    return df


def split_data(df, features, target):

    X = df[features]
    y = df[target]

    return train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )


def scale_features(X_train, X_test, scaler_path):

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    Path(scaler_path).parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(scaler, scaler_path)

    return X_train_scaled, X_test_scaled

