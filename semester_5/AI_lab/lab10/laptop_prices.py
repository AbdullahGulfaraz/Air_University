import pandas as pd

laptops = pd.DataFrame({
    "brand": ["Dell", "HP", "Lenovo", "Dell", "HP", "Lenovo", "Asus", "Asus"],
    "ram_gb": [8, 16, 8, 16, 8, 16, 16, 8],
    "price": [95, 140, 85, 150, 90, 135, 120, 80],
})

print("Shape:", laptops.shape)

filtered = laptops[(laptops["ram_gb"] >= 16) & (laptops["price"] < 140)]
print(filtered)

avg_brand = laptops.groupby("brand")["price"].mean().sort_values(ascending=False)
print(avg_brand)

laptops["price_per_gb"] = (laptops["price"] / laptops["ram_gb"]).round(1)
lowest_two = laptops.sort_values("price_per_gb").head(2)
print(lowest_two)
print(laptops[laptops["brand"] == "Dell"])