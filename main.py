import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

# =========================
# PATH SETUP
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "dataset_original.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================
# 1. LOAD DATA
# =========================
def load_data():
    try:
        df = pd.read_csv(DATA_PATH)
        print("✔ Data loaded")
        return df
    except Exception as e:
        print("Error loading data:", e)
        return None

# =========================
# 2. CLEAN DATA
# =========================
def clean_data(df):
    df = df.drop_duplicates()
    df = df.fillna(0)
    df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
    df = df.dropna(subset=['Timestamp'])
    return df

# =========================
# 3. FILTER DATA
# =========================
def filter_data(df):
    return df[df['Joint_ID'] == 6]

# =========================
# 4. TRANSFORM DATA
# =========================
def transform_data(df):
    df['Energy_Class_Num'] = df['Energy_Class'].map({
        'Low': 1,
        'Medium': 2,
        'High': 3
    })
    return df

# =========================
# 5. STATISTICS (NUMPY REQUIRED)
# =========================
def compute_stats(df):
    data = df['Energy_Class_Num']

    print("\n===== STATISTICS =====")
    print("Mean:", np.mean(data))
    print("Median:", np.median(data))
    print("Std:", np.std(data))
    print("Variance:", np.var(data))
    print("Skewness:", df['Energy_Class_Num'].skew())

# =========================
# 6. ANOMALY DETECTION
# =========================
def detect_anomalies(df):
    threshold = df['Energy_Class_Num'].mean() + df['Energy_Class_Num'].std()
    df['Anomaly'] = df['Energy_Class_Num'] > threshold
    print("Anomalies:", df['Anomaly'].sum())
    return df

# =========================
# 7. STATIC GRAPHS (3 REQUIRED)
# =========================
def static_graphs(df):

    # Histogram
    plt.figure()
    plt.hist(df['Energy_Class_Num'], bins=3, edgecolor='black')
    plt.title("Energy Histogram")
    plt.savefig(os.path.join(OUTPUT_DIR, "histogram.png"))
    plt.close()

    # Boxplot
    plt.figure()
    plt.boxplot(df['Energy_Class_Num'])
    plt.title("Energy Boxplot")
    plt.savefig(os.path.join(OUTPUT_DIR, "boxplot.png"))
    plt.close()

    # Heatmap
    plt.figure()
    corr = df[['Energy_Class_Num', 'Joint_ID']].corr()
    plt.imshow(corr, cmap='coolwarm')
    plt.colorbar()
    plt.title("Correlation Heatmap")
    plt.xticks([0,1], ['Energy','Joint'])
    plt.yticks([0,1], ['Energy','Joint'])
    plt.savefig(os.path.join(OUTPUT_DIR, "heatmap.png"))
    plt.close()

# =========================
# 8. ANIMATION 1 (ENERGY OVER TIME)
# =========================
def animation_energy(df):

    fig, ax = plt.subplots()
    x, y = [], []

    def update(i):
        ax.clear()
        x.append(df['Timestamp'].iloc[i])
        y.append(df['Energy_Class_Num'].iloc[i])

        ax.plot(x, y, color='blue')
        ax.set_title("Energy Over Time (Joint 6)")
        plt.xticks(rotation=45)

    ani = animation.FuncAnimation(fig, update, frames=len(df), interval=200)
    ani.save(os.path.join(OUTPUT_DIR, "animation_energy.gif"), writer='pillow')
    plt.close()

# =========================
# 9. ANIMATION 2 (MULTI-JOINT)
# =========================
def animation_multi_joint(df):

    fig, ax = plt.subplots()
    joints = df['Joint_ID'].unique()

    def update(i):
        ax.clear()

        for j in joints:
            subset = df[df['Joint_ID'] == j].iloc[:i+1]
            ax.scatter(subset['Timestamp'], subset['Energy_Class_Num'], label=f"Joint {j}")

        ax.set_title("Multi-Joint Energy Behavior")
        ax.legend()
        plt.xticks(rotation=45)

    ani = animation.FuncAnimation(fig, update, frames=10, interval=500)
    ani.save(os.path.join(OUTPUT_DIR, "animation_multi_joint.gif"), writer='pillow')
    plt.close()

# =========================
# MAIN PIPELINE
# =========================
def main():
    df = load_data()
    if df is None:
        return

    df = clean_data(df)
    df = filter_data(df)
    df = transform_data(df)

    compute_stats(df)
    df = detect_anomalies(df)

    static_graphs(df)
    animation_energy(df)
    animation_multi_joint(df)

    print("\n✔ PROJECT COMPLETE")

# RUN
if __name__ == "__main__":
    main()