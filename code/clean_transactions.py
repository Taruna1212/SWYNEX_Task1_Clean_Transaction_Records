#original dataset 
import pandas as pd

df = pd.read_csv("Input/Retail_Sales_Analysis/retail-sales-raw.csv")

print("Original dataset:", df.shape)
    
#Remove exact duplicates
before =len(df)
df= df.drop_duplicates(keep='first')
after =len(df)
duplicate_removed = before-after
print("rows after cleaning:",after)   
print("remaining records:",duplicate_removed)
    
#This removes unnecessary spaces and standardises category names.
df["category"] = df["category"].str.strip().str.title()
    
#Identify invalid dates
df["date"] = pd.to_datetime(
df["date"],
format="%Y-%m-%d",
errors="coerce"
)
invalid_dates = df["date"].isnull()
print("Invalid dates:", invalid_dates.sum())
    
#Identify missing prices
missing_prices = df["unit_price"].isnull()
print("Missing prices:", missing_prices.sum())
    
#Separate invalid records
quarantine_condition = invalid_dates | missing_prices
quarantine = df[quarantine_condition].copy()
clean_df = df[~quarantine_condition].copy()
print("Quarantined records:", len(quarantine))
print("Accepted records:", len(clean_df))
    
#Calculate sales amount
clean_df["sales_amount"] = 0.0
valid_sales = clean_df["returned"].eq(False)
clean_df.loc[valid_sales, "sales_amount"] = (
    clean_df.loc[valid_sales, "quantity"] *
    clean_df.loc[valid_sales, "unit_price"]
    )
    
clean_df.to_csv(
    "Output/retail-sales-clean.csv",
    index=False
    )
    
quarantine.to_csv(
    "Output/quarantine-records.csv",
    index=False
    )
    
quality_log = pd.DataFrame({
    "Issue": [
        "Original Records",
        "Exact Duplicates Removed",
        "Invalid Dates",
        "Missing Unit Prices",
        "Quarantined Records",
        "Accepted Records"
    ],
    "Count": [
        len(pd.read_csv("input\Retail_Sales_Analysis\Retail-sales-raw-working.csv")),
        duplicate_removed,
        invalid_dates.sum(),
        missing_prices.sum(),
        len(quarantine),
        len(clean_df)
    ]
})

quality_log.to_csv(
    "output/quality_log.csv",
    index=False
)

print("Quality Log generated successfully!")
print("Duplicate rows removed:", 25)

    
    
    
    
        
    
    
    