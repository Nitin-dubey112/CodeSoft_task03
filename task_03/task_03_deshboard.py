
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("cleaned_customers.csv")

# City-wise customer count
city_counts = data["City"].value_counts()

# Create bar chart
plt.figure(figsize=(10, 5))

plt.bar(
    city_counts.index,
    city_counts.values,
    color="skyblue",
    edgecolor="black"
)

plt.title("Customer Distribution by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("task03_bar_chart.png", dpi=300)
plt.close()

print("Bar chart created successfully!")

# Gender distribution
gender_counts = data["Gender"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    gender_counts.values,
    labels=gender_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["skyblue", "lightcoral", "lightgreen"],
    wedgeprops={"edgecolor": "black"}
)

plt.title("Customer Gender Distribution")

plt.savefig("task03_pie_chart.png", dpi=300, bbox_inches="tight")
plt.close()

print("Pie chart created successfully!")
# Purchase amount by customer ID
plt.figure(figsize=(10, 5))

plt.plot(
    data["Customer_ID"],
    data["Purchase_Amount"],
    marker="o",
    color="green"
)

plt.title("Purchase Amount by Customer ID")
plt.xlabel("Customer ID")
plt.ylabel("Purchase Amount")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("task03_line_chart.png", dpi=300)
plt.close()

print("Line chart created successfully!")
# Purchase amount distribution
plt.figure(figsize=(8, 5))

plt.hist(
    data["Purchase_Amount"],
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Distribution of Purchase Amount")
plt.xlabel("Purchase Amount")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("task03_histogram.png", dpi=300)
plt.close()

print("Histogram created successfully!")
# Age vs Purchase Amount
plt.figure(figsize=(8, 5))

plt.scatter(
    data["Age"],
    data["Purchase_Amount"],
    color="purple",
    edgecolors="black"
)

plt.title("Age vs Purchase Amount")
plt.xlabel("Customer Age")
plt.ylabel("Purchase Amount")

plt.tight_layout()
plt.savefig("task03_scatter_plot.png", dpi=300)
plt.close()

print("Scatter plot created successfully!")