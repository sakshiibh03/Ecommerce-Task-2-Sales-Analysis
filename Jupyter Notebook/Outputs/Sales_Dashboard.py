#!/usr/bin/env python
# coding: utf-8

# In[9]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Locate the project folder
documents_path = os.path.expanduser("~/Documents")

project_path = os.path.join(
    documents_path,
    "Sakshi_Bhandari_Data_Science_Internship_Week_1"
)

# Locate the cleaned dataset
file_path = os.path.join(
    project_path,
    "Dataset",
    "Cleaned Dataset",
    "ecommerce_cleaned.csv"
)

# Load dataset
df = pd.read_csv(file_path)

# Display dataset
display(df.head())

print("Dataset Shape:", df.shape)


# **Preparing the dashboard data**

# In[10]:


# Filter delivered transactions
delivered_sales = df[
    (df["Delivery Status"] == "Delivered") &
    (df["Quantity"] > 0)
].copy()

# Calculate KPIs
total_revenue = delivered_sales["Total Amount"].sum()

total_orders = delivered_sales["Order ID"].nunique()

average_order_value = (
    delivered_sales.dropna(subset=["Order ID"])["Total Amount"].sum()
    / total_orders
)

total_units_sold = delivered_sales["Quantity"].sum()

# Display KPI values
print("Total Revenue:", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Average Order Value:", round(average_order_value, 2))
print("Total Units Sold:", total_units_sold)


# **KPI cards**

# In[13]:


fig, ax = plt.subplots(figsize=(14, 3))

# Remove axes
ax.axis("off")

# Dashboard title
fig.suptitle(
    "E-COMMERCE SALES DASHBOARD",
    fontsize=20,
    fontweight="bold",
    y=0.98
)

# KPI details
kpis = [
    ("TOTAL REVENUE", f"₹{total_revenue:,.2f}"),
    ("TOTAL ORDERS", f"{total_orders:,}"),
    ("AVERAGE ORDER VALUE", f"₹{average_order_value:,.2f}"),
    ("TOTAL UNITS SOLD", f"{total_units_sold:,.0f}")
]

# Create KPI cards
for i, (label, value) in enumerate(kpis):
    x = 0.02 + i * 0.245

    ax.text(
        x + 0.11, 0.58,
        label,
        transform=ax.transAxes,
        ha="center",
        fontsize=10,
        fontweight="bold"
    )

    ax.text(
        x + 0.11, 0.30,
        value,
        transform=ax.transAxes,
        ha="center",
        fontsize=17,
        fontweight="bold"
    )

    ax.add_patch(
        plt.Rectangle(
    (x, 0.12), 0.22, 0.65,
    transform=ax.transAxes,
    facecolor="#EAF3FA",
    edgecolor="#9BBAD3",
    linewidth=1.2,
    alpha=0.8
)
    )

plt.tight_layout()
plt.show()


# In[15]:


monthly_data = delivered_sales.dropna(subset=["Order Date"]).copy()

monthly_data["Order Date"] = pd.to_datetime(
    monthly_data["Order Date"],
    errors="coerce"
)

monthly_data = monthly_data.dropna(subset=["Order Date"])

monthly_data["Month"] = monthly_data["Order Date"].dt.to_period("M")

monthly_revenue = monthly_data.groupby("Month")["Total Amount"].sum()

print(monthly_revenue)


# **Monthly Revenue Chart**

# In[19]:


fig, ax = plt.subplots(figsize=(12, 5))

months = monthly_revenue.index.astype(str)
revenue = monthly_revenue.values

# Revenue line
ax.plot(
    range(len(revenue)),
    revenue,
    color="#4A86B8",
    linewidth=2.5,
    marker="o",
    markersize=6
)

# Light blue area shading
ax.fill_between(
    range(len(revenue)),
    revenue,
    color="#BFD7EA",
    alpha=0.35
)

# Find highest, middle and lowest values
highest_idx = revenue.argmax()
lowest_idx = revenue.argmin()
middle_idx = len(revenue) // 2

# Highest value
ax.annotate(
    f"Highest\n{months[highest_idx]}\n₹{revenue[highest_idx]:,.0f}",
    xy=(highest_idx, revenue[highest_idx]),
    xytext=(0, 40),
    textcoords="offset points",
    ha="center",
    fontsize=8,
    fontweight="bold",
    color="#24476B",
    arrowprops=dict(arrowstyle="->", color="#4A86B8")
)

# Middle value
ax.annotate(
    f"Middle\n{months[middle_idx]}\n₹{revenue[middle_idx]:,.0f}",
    xy=(middle_idx, revenue[middle_idx]),
    xytext=(0, -60),
    textcoords="offset points",
    ha="center",
    fontsize=8,
    fontweight="bold",
    color="#24476B",
    arrowprops=dict(arrowstyle="->", color="#4A86B8")
)

# Lowest value
ax.annotate(
    f"Lowest\n{months[lowest_idx]}\n₹{revenue[lowest_idx]:,.0f}",
    xy=(lowest_idx, revenue[lowest_idx]),
    xytext=(0, 40),
    textcoords="offset points",
    ha="center",
    fontsize=8,
    fontweight="bold",
    color="#24476B",
    arrowprops=dict(arrowstyle="->", color="#4A86B8")
)

# Chart title and labels
ax.set_title(
    "Monthly Revenue Trend",
    fontsize=15,
    fontweight="bold",
    color="#24476B",
    pad=20
)

ax.set_xlabel("Month", fontsize=10)
ax.set_ylabel("Revenue (₹)", fontsize=10)

# X-axis formatting
ax.set_xticks(range(len(months)))
ax.set_xticklabels(months, rotation=45, ha="right")

# Chart styling
ax.set_ylim(0, max(revenue) * 1.35)
ax.grid(axis="y", alpha=0.2)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.show()


# **Revenue by Category**

# In[20]:


# Revenue by Category
category_data = delivered_sales.copy()
category_data["Category"] = category_data["Category"].fillna("Unknown")

category_revenue = (
    category_data.groupby("Category")["Total Amount"]
    .sum()
    .sort_values(ascending=False)
)

print(category_revenue)


# In[21]:


fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.bar(
    category_revenue.index,
    category_revenue.values,
    color=["#4A86B8", "#6F9FC5", "#8DB5D3",
           "#A9C9DF", "#C4DCEC", "#DCEAF4"],
    edgecolor="#FFFFFF",
    linewidth=1
)

# Add revenue labels
ax.bar_label(
    bars,
    labels=[f"₹{value:,.0f}" for value in category_revenue.values],
    padding=4,
    fontsize=9,
    fontweight="bold",
    color="#24476B"
)

ax.set_title(
    "Revenue by Product Category",
    fontsize=15,
    fontweight="bold",
    color="#24476B",
    pad=18
)

ax.set_xlabel("Category")
ax.set_ylabel("Revenue (₹)")

ax.set_ylim(0, category_revenue.max() * 1.18)

ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.xticks(rotation=15, ha="right")
plt.tight_layout()
plt.show()


# **Revenue by City**

# In[22]:


city_revenue = (
    delivered_sales.groupby("City or Region")["Total Amount"]
    .sum()
    .sort_values(ascending=False)
)

print(city_revenue)


# In[23]:


fig, ax = plt.subplots(figsize=(10, 6))

city_plot = city_revenue.sort_values(ascending=True)

colors = [
    "#DCEAF4", "#C4DCEC", "#B5D2E5",
    "#A9C9DF", "#9BBFD9", "#8DB5D3",
    "#7FAACD", "#6F9FC5", "#6294BC",
    "#5589B3", "#4A86B8"
]

bars = ax.barh(
    city_plot.index,
    city_plot.values,
    color=colors,
    edgecolor="white"
)

# Add revenue labels
ax.bar_label(
    bars,
    labels=[f"₹{value:,.0f}" for value in city_plot.values],
    padding=5,
    fontsize=8,
    color="#24476B",
    fontweight="bold"
)

ax.set_title(
    "Revenue by City",
    fontsize=15,
    fontweight="bold",
    color="#24476B",
    pad=18
)

ax.set_xlabel("Revenue (₹)")
ax.set_ylabel("City")

ax.set_xlim(0, city_plot.max() * 1.25)

ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.show()


# **Customer Distribution Chart**

# In[24]:


# Prepare customer data
customer_data = delivered_sales.dropna(
    subset=["Customer ID", "Order ID"]
).copy()

customer_summary = (
    customer_data.groupby("Customer ID")
    .agg(Total_Orders=("Order ID", "nunique"))
)

customer_summary["Customer_Type"] = np.where(
    customer_summary["Total_Orders"] > 1,
    "Repeat Customer",
    "One-Time Customer"
)

customer_type_counts = customer_summary["Customer_Type"].value_counts()

print(customer_type_counts)


# In[25]:


fig, ax = plt.subplots(figsize=(7, 6))

colors = ["#4A86B8", "#BFD7EA"]

wedges, texts, autotexts = ax.pie(
    customer_type_counts,
    labels=customer_type_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    pctdistance=0.75,
    wedgeprops=dict(
        width=0.4,
        edgecolor="white",
        linewidth=2
    ),
    textprops=dict(
        color="#24476B",
        fontsize=10
    )
)

# Style percentage labels
for text in autotexts:
    text.set_fontweight("bold")
    text.set_fontsize(11)

# Add centre text
ax.text(
    0, 0,
    f"{customer_summary.shape[0]}\nCustomers",
    ha="center",
    va="center",
    fontsize=13,
    fontweight="bold",
    color="#24476B"
)

ax.set_title(
    "Customer Distribution by Type",
    fontsize=15,
    fontweight="bold",
    color="#24476B",
    pad=18
)

plt.tight_layout()
plt.show()


# In[26]:


# ==========================================
# E-COMMERCE SALES DASHBOARD
# ==========================================

fig = plt.figure(figsize=(17, 12))
fig.patch.set_facecolor("#F5F9FC")

# Dashboard layout
gs = fig.add_gridspec(
    3, 2,
    height_ratios=[1.1, 3.2, 3.2],
    hspace=0.42,
    wspace=0.25
)

# Main dashboard title
fig.suptitle(
    "E-COMMERCE SALES DASHBOARD",
    fontsize=22,
    fontweight="bold",
    color="#24476B",
    y=0.98
)


# ==========================================
# 1. KPI CARDS
# ==========================================

ax_kpi = fig.add_subplot(gs[0, :])
ax_kpi.axis("off")

kpis = [
    ("TOTAL REVENUE", f"₹{total_revenue:,.2f}"),
    ("TOTAL ORDERS", f"{total_orders:,}"),
    ("AVERAGE ORDER VALUE", f"₹{average_order_value:,.2f}"),
    ("TOTAL UNITS SOLD", f"{total_units_sold:,.0f}")
]

for i, (label, value) in enumerate(kpis):

    x = 0.015 + i * 0.247

    ax_kpi.add_patch(
        plt.Rectangle(
            (x, 0.10), 0.225, 0.78,
            transform=ax_kpi.transAxes,
            facecolor="#EAF3FA",
            edgecolor="#9BBAD3",
            linewidth=1.3,
            alpha=0.9
        )
    )

    ax_kpi.text(
        x + 0.1125, 0.64,
        label,
        transform=ax_kpi.transAxes,
        ha="center",
        fontsize=10,
        fontweight="bold",
        color="#527797"
    )

    ax_kpi.text(
        x + 0.1125, 0.35,
        value,
        transform=ax_kpi.transAxes,
        ha="center",
        fontsize=17,
        fontweight="bold",
        color="#24476B"
    )


# ==========================================
# 2. MONTHLY REVENUE TREND
# ==========================================

ax1 = fig.add_subplot(gs[1, 0])

months = monthly_revenue.index.astype(str)
revenue = monthly_revenue.values

ax1.plot(
    range(len(revenue)),
    revenue,
    color="#4A86B8",
    linewidth=2.5,
    marker="o",
    markersize=5
)

ax1.fill_between(
    range(len(revenue)),
    revenue,
    color="#BFD7EA",
    alpha=0.35
)

# Highest, middle and lowest values
highest_idx = revenue.argmax()
lowest_idx = revenue.argmin()
middle_idx = len(revenue) // 2

annotations = [
    (highest_idx, "Highest", 35),
    (middle_idx, "Middle", -55),
    (lowest_idx, "Lowest", 35)
]

for idx, label, offset in annotations:

    ax1.annotate(
        f"{label}\n{months[idx]}\n₹{revenue[idx]:,.0f}",
        xy=(idx, revenue[idx]),
        xytext=(0, offset),
        textcoords="offset points",
        ha="center",
        fontsize=7,
        fontweight="bold",
        color="#24476B",
        arrowprops=dict(
            arrowstyle="->",
            color="#4A86B8",
            lw=0.9
        )
    )

ax1.set_title(
    "Monthly Revenue Trend",
    fontsize=13,
    fontweight="bold",
    color="#24476B",
    pad=15
)

ax1.set_xlabel("Month")
ax1.set_ylabel("Revenue (₹)")

ax1.set_xticks(range(len(months)))
ax1.set_xticklabels(months, rotation=45, ha="right", fontsize=8)

ax1.set_ylim(0, max(revenue) * 1.4)
ax1.grid(axis="y", alpha=0.2)


# ==========================================
# 3. REVENUE BY PRODUCT CATEGORY
# ==========================================

ax2 = fig.add_subplot(gs[1, 1])

category_colors = [
    "#4A86B8", "#6F9FC5", "#8DB5D3",
    "#A9C9DF", "#C4DCEC", "#DCEAF4"
]

bars = ax2.bar(
    category_revenue.index,
    category_revenue.values,
    color=category_colors[:len(category_revenue)],
    edgecolor="white"
)

ax2.bar_label(
    bars,
    labels=[
        f"₹{value:,.0f}"
        for value in category_revenue.values
    ],
    padding=3,
    fontsize=8,
    fontweight="bold",
    color="#24476B"
)

ax2.set_title(
    "Revenue by Product Category",
    fontsize=13,
    fontweight="bold",
    color="#24476B",
    pad=15
)

ax2.set_xlabel("Category")
ax2.set_ylabel("Revenue (₹)")

ax2.set_ylim(0, category_revenue.max() * 1.22)
ax2.tick_params(axis="x", rotation=20, labelsize=8)
ax2.grid(axis="y", alpha=0.2)


# ==========================================
# 4. REVENUE BY CITY
# ==========================================

ax3 = fig.add_subplot(gs[2, 0])

city_plot = city_revenue.sort_values(ascending=True)

city_colors = [
    "#DCEAF4", "#C4DCEC", "#B5D2E5",
    "#A9C9DF", "#9BBFD9", "#8DB5D3",
    "#7FAACD", "#6F9FC5", "#6294BC",
    "#5589B3", "#4A86B8"
]

bars = ax3.barh(
    city_plot.index,
    city_plot.values,
    color=city_colors[:len(city_plot)],
    edgecolor="white"
)

ax3.bar_label(
    bars,
    labels=[
        f"₹{value:,.0f}"
        for value in city_plot.values
    ],
    padding=4,
    fontsize=8,
    fontweight="bold",
    color="#24476B"
)

ax3.set_title(
    "Revenue by City",
    fontsize=13,
    fontweight="bold",
    color="#24476B",
    pad=15
)

ax3.set_xlabel("Revenue (₹)")
ax3.set_ylabel("City")

ax3.set_xlim(0, city_plot.max() * 1.25)
ax3.grid(axis="x", alpha=0.2)


# ==========================================
# 5. CUSTOMER DISTRIBUTION
# ==========================================

ax4 = fig.add_subplot(gs[2, 1])

customer_colors = ["#4A86B8", "#BFD7EA"]

wedges, texts, autotexts = ax4.pie(
    customer_type_counts,
    labels=customer_type_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=customer_colors,
    pctdistance=0.75,
    wedgeprops=dict(
        width=0.4,
        edgecolor="white",
        linewidth=2
    ),
    textprops=dict(
        color="#24476B",
        fontsize=10
    )
)

for text in autotexts:
    text.set_fontweight("bold")
    text.set_fontsize(11)

ax4.text(
    0, 0,
    f"{customer_summary.shape[0]}\nCustomers",
    ha="center",
    va="center",
    fontsize=14,
    fontweight="bold",
    color="#24476B"
)

ax4.set_title(
    "Customer Distribution by Type",
    fontsize=13,
    fontweight="bold",
    color="#24476B",
    pad=15
)


# ==========================================
# FINAL FORMATTING
# ==========================================

for ax in [ax1, ax2, ax3, ax4]:
    ax.set_facecolor("#FFFFFF")

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.spines["left"].set_color("#D5E2EC")
    ax.spines["bottom"].set_color("#D5E2EC")

    ax.tick_params(colors="#45627C")

    ax.set_axisbelow(True)

plt.subplots_adjust(
    top=0.92,
    bottom=0.07,
    left=0.07,
    right=0.97
)

plt.show()


# In[27]:


# Create dashboard output folder if it doesn't exist
dashboard_folder = os.path.join(
    project_path,
    "Outputs",
    "Dashboards"
)

os.makedirs(dashboard_folder, exist_ok=True)

# Save dashboard as PNG
dashboard_path = os.path.join(
    dashboard_folder,
    "Ecommerce_Sales_Dashboard.png"
)

fig.savefig(
    dashboard_path,
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

print("Dashboard saved successfully!")
print(dashboard_path)


# In[ ]:


notebook_folder = os.path.join(
    project_path,
    "Jupyter Notebook"
)

os.makedirs(notebook_folder, exist_ok=True)

python_file_path = os.path.join(
    notebook_folder,
    "Sales_Dashboard.py"
)

get_ipython().system('jupyter nbconvert --to script "{os.path.join(os.getcwd(), \'sales dashboard.ipynb\')}" --output "{python_file_path}"')

print("Python file saved:")
print(python_file_path)

