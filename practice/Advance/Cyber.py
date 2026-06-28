import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt

# --- 1. Simulate Network Data (for demonstration) ---
# In a real scenario, this would be data loaded from network logs or packet captures.
# We create a simple dataset with two features: 'packet_size' and 'packet_rate'
# 'Anomalies' are data points that don't fit the normal pattern.

# Normal data points (most of our data)
np.random.seed(42)
normal_data = {
    'packet_size': np.random.randint(50, 150, 80),
    'packet_rate': np.random.randint(10, 50, 80)
}
# Malicious/Anomalous data points (the threats we want to find)
attack_data = {
    'packet_size': np.random.randint(200, 500, 20), # Large packets might indicate data exfiltration
    'packet_rate': np.random.randint(80, 120, 20)  # High rate might be a DoS attempt
}

df_normal = pd.DataFrame(normal_data)
df_attack = pd.DataFrame(attack_data)
df_all = pd.concat([df_normal, df_attack], ignore_index=True)

# --- 2. Train the AI Model (Anomaly Detector) ---
# We use Isolation Forest, which learns what "normal" looks like.
# The 'contamination' parameter estimates the proportion of outliers in the data.
model = IsolationForest(contamination=0.2, random_state=42) # We know we have 20% anomalies
model.fit(df_all[['packet_size', 'packet_rate']])

# --- 3. Use the Model to Predict Anomalies ---
# The model gives each data point a score and a prediction:
# 1 = Normal, -1 = Anomaly/Intrusion
df_all['prediction'] = model.predict(df_all[['packet_size', 'packet_rate']])

# Filter out the detected anomalies
anomalies = df_all[df_all['prediction'] == -1]
normal_traffic = df_all[df_all['prediction'] == 1]

# --- 4. Visualize the Results ---
print(f"Total data points analyzed: {len(df_all)}")
print(f"Normal traffic points detected: {len(normal_traffic)}")
print(f"Potential intrusions (anomalies) detected: {len(anomalies)}")

plt.figure(figsize=(8, 5))
plt.scatter(normal_traffic['packet_size'], normal_traffic['packet_rate'], c='blue', label='Normal Traffic')
plt.scatter(anomalies['packet_size'], anomalies['packet_rate'], c='red', label='Potential Intrusion (Anomaly)')
plt.xlabel('Packet Size')
plt.ylabel('Packet Rate')
plt.title('AI-Powered Anomaly Detection in Network Traffic')
plt.legend()
plt.show()

# --- 5. Simple Explanation ---
# You can see the red points are far away from the main cluster of blue points,
# which represents the "normal" network behavior the AI learned. The AI successfully
# isolated these unusual data points as potential security threats.