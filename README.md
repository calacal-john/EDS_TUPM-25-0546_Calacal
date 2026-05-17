# ROB-01: Actuator Backlash Anomaly Detection Using Robotic Joint Telemetry

## Project Description

Robotic systems rely heavily on stable actuator mechanisms and accurate telemetry monitoring to maintain operational precision and system reliability. This project analyzes robotic joint telemetry data using statistical engineering methods to identify abnormal actuator behavior associated with possible backlash effects.

The system focuses on Joint 6 telemetry activity and evaluates actuator energy behavior using statistical analysis and threshold-based anomaly detection techniques. A Python-based analytics pipeline was developed for data preprocessing, statistical computation, anomaly detection, and visualization.

---

## Features

* Telemetry data preprocessing and cleaning
* Joint 6 telemetry filtering
* Statistical analysis using descriptive metrics
* Threshold-based anomaly detection
* Time-series telemetry visualization
* Histogram distribution analysis
* Boxplot visualization
* Correlation heatmap generation
* Engineering interpretation of telemetry behavior

---

## Statistical Methods Used

The project applies several statistical methods for telemetry evaluation, including:

* Mean
* Median
* Variance
* Standard Deviation
* Skewness
* Correlation Analysis
* Threshold-Based Anomaly Detection

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Pillow

---

## Methodology

The telemetry dataset was processed using a structured analytics pipeline consisting of:

Dataset Loading
→ Data Cleaning
→ Duplicate Removal
→ Missing Value Handling
→ Joint 6 Filtering
→ Energy Encoding
→ Statistical Analysis
→ Anomaly Detection
→ Visualization

The anomaly detection framework identifies telemetry values exceeding the statistical threshold:

Threshold = Mean + Standard Deviation

Detected anomalies may indicate unstable actuator behavior, irregular energy fluctuations, temporary overload conditions, or possible mechanical backlash effects.

---

## Outputs

The system generates:

* Statistical summaries
* Time-series telemetry graphs
* Histogram visualizations
* Boxplot visualizations
* Correlation heatmaps
* Anomaly detection results

All generated outputs are saved in the `outputs/` directory.

---

## How to Run
py main.py

---

## Project Goal

The objective of this project is to demonstrate how statistical telemetry analysis can support robotic condition monitoring, anomaly detection, and predictive maintenance applications.
