
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Data
df = pd.read_csv(r"C:\Users\Dishanth\OneDrive\Desktop\Ubercleaned.csv")

# Preprocess
df['RequestTime'] = pd.to_datetime(df['RequestTime'])
df['Request Hour'] = df['RequestTime'].dt.hour
df['Request Day'] = df['RequestTime'].dt.day_name()

# Visualization 1: Trip Status Distribution
sns.countplot(data=df, x='Status')
plt.title("Trip Status Distribution")
plt.show()



# Visualization 2: Pickup Point Count
sns.countplot(data=df, x='PickupPoint')
plt.title("PickupPoint Count")
plt.show()



# Visualization 3: Requests per Hour
sns.histplot(df['Request Hour'], bins=24)
plt.title("Requests per Hour")
plt.show()


# Visualization 4: Trip Status by Pickup Point
sns.countplot(data=df, x='PickupPoint', hue='Status')
plt.title("Trip Status by PickupPoint")
plt.show()



# Visualization 5: Trip Status by Hour
plt.figure(figsize=(12,6))
sns.countplot(data=df, x='Request Hour', hue='Status')
plt.title("Trip Status by Hour")
plt.show()



# Visualization 6: Heatmap of Status by Hour and Pickup
heatmap_data = df.groupby(['Request Hour', 'PickupPoint'])['Status'].value_counts().unstack().fillna(0)
plt.figure(figsize=(12,6))
sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlGnBu')
plt.title("Status Heatmap by Hour and Pickup Point")
plt.show()



# Visualization 7: Hourly Distribution of Status (Stacked Bar)
df.groupby(['Request Hour', 'Status']).size().unstack().plot(kind='bar', stacked=True, figsize=(12,6))
plt.title("Hourly Distribution of Trip Status")
plt.ylabel("Number of Requests")
plt.show()



# Visualization 8: Demand by Weekday
sns.countplot(data=df, x='Request Day', order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'])
plt.title("Requests by Day of the Week")
plt.xticks(rotation=45)
plt.show()



# Visualization 9: Pickup Point by Weekday
plt.figure(figsize=(10,5))
sns.countplot(data=df, x='Request Day', hue='PickupPoint')
plt.title("Pickup Location Trends by Day")
plt.xticks(rotation=45)
plt.show()



# Visualization 10: Cancellation Trends by Hour
cancelled = df[df['Status'] == 'Cancelled']
sns.histplot(cancelled['Request Hour'], bins=24, color='orange')
plt.title("Cancellations by Hour")
plt.show()


# Visualization 11: No Car Availability Trend
no_cars = df[df['Status'] == 'No Cars Available']
sns.histplot(no_cars['Request Hour'], bins=24, color='red')
plt.title("No Cars Available by Hour")
plt.show()



# Visualization 12: Success Trends by Hour
completed = df[df['Status'] == 'Trip Completed']
sns.histplot(completed['Request Hour'], bins=24, color='green')
plt.title("Completed Trips by Hour")
plt.show()



# Visualization 13: Boxplot – Hour vs. Status
sns.boxplot(x='Status', y='Request Hour', data=df)
plt.title("Request Time Distribution by Status")
plt.show()



# Visualization 14: Correlation Heatmap
corr = df[['Request Hour']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()


# Visualization 15: Pair Plot
sns.pairplot(df[['Request Hour']], diag_kind='kde')
plt.suptitle("Pair Plot of Request Hour", y=1.02)
plt.show()



