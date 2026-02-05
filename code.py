import pandas as pd 
from sklearn.preprocessing import OrdinalEncoder, OneHotEncoder, TargetEncoder
data = pd.read_csv("./encoding_practice_data_v2.csv")

cols = data.columns
for col in cols:
    print(f"The {col} has => {data[col].nunique()} unique values.")
    print("---"*50)


# Ordinal Encoder
ordEnc = OrdinalEncoder()
print(ordEnc.fit_transform(data[["education_level"]])[:5])

# One-Hot Encoder
oneEnc = OneHotEncoder()
print(oneEnc.fit_transform(data[["customer_tier", "payment_method"]]).toarray()[:5])

# Target Encoder
data["will_return_int"] = data["will_return"].map({"Yes": 1, "No": 0})
tarEnc = TargetEncoder(smooth="auto", cv=5)  # Those are the default value
print(data[["city"]][:5])
print(tarEnc.fit_transform(data[["city"]], data["will_return_int"])[:5])
