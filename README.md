# 🌌 Universal Data Autopilot
> **Zero-Configuration, Industrial-Grade Data Intelligence Engine.**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Plotly](https://img.shields.io/badge/Visuals-Plotly-brightgreen.svg?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/python/)
[![Architecture](https://img.shields.io/badge/Architecture-Modular-orange.svg?style=for-the-badge)](https://github.com/google-deepmind/antigravity)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

The **Universal Data Autopilot** is a state-of-the-art analytical framework designed to transform raw, messy datasets into executive-level interactive dashboards with **zero manual intervention**. Originally evolved from a specialized Sales Insights tool, it now stands as a brand-agnostic engine capable of mastering any tabular data structure.

---

## ✨ Core Pillars of Intelligence

### 🏗️ 1. Autonomous Data Discovery
The engine automatically scans your environment, detects SQL databases or CSV clusters, and intelligently selects the "Master Analysis" file based on file size and semantic relevance.

### 🧩 2. Industrial ETL Pipeline
*   **Semantic Cleaning**: Auto-detects dates, fixes numeric inconsistencies (symbols, commas, currency codes), and handles missing values.
*   **KPI Targeting**: Uses heuristic scanning to identify revenue, profit, and volume metrics without hard-coded column mapping.

### 📊 3. Executive Command Center
High-fidelity, dark-mode interactive visualizations powered by **Plotly**.
*   **Interactive KPIs**: Real-time revenue and volume indicators.
*   **Time-Series Intelligence**: Monthly trend analysis with predictive area charting.
*   **Strategic Maps**: Treemap-based contribution analysis for market/product segmentation.

---

## 🛠️ System Architecture

The Autopilot follows a high-efficiency linear pipeline, ensuring data integrity from raw ingestion to final executive insight.

```mermaid
graph TD
    A[📂 Raw Data Source] -->|Auto-Discovery| B{🔍 Detection Engine}
    B -->|CSV/SQL| C[🏗️ ETL Pipeline]
    C -->|Semantic Cleaning| D[🧼 Processing Layer]
    D -->|KPI Targeting| E[🎯 Intelligence Hub]
    E -->|Statistical Audit| F[📊 Presentation Layer]
    F -->|Plotly| G[🌌 Executive Dashboard]
    
    subgraph "The Autopilot Core"
    B
    C
    D
    E
    end
    
    style G fill:#00FFC6,stroke:#333,stroke-width:2px,color:#000
    style A fill:#2D7DFF,stroke:#333,stroke-width:2px,color:#fff
```

---

## 📂 Project Structure

```text
.
├── universal_analyser.ipynb    # Core Autonomous Analytical Engine
├── Sales_Insights_fullProject.pbix # Legacy BI Dashboard
├── requirements.txt            # Industrial Stack Dependencies
├── .gitignore                  # Repository Integrity Rules
├── README.md                   # Project Command Center
├── legacy/                     # Archived Development & Source Files
│   ├── Atliq_Full_Analysis.ipynb
│   ├── prepare_data.py 
│   └── Sales_Insights_Using_SQL.sql
└── readme/                     # Project Assets & Technical Specs
    ├── dataflow.png            # Visual Process Architecture
    └── Atliq_Hardware_Legacy.md# Legacy Project Heritage
```

---

## 🚀 Getting Started

### Prerequisites
Ensure you have the industrial stack installed:
```bash
pip install -r requirements.txt
```

### Quick Launch
1.  **Drop your Data**: Place any CSV or SQL file in the root directory.
2.  **Ignite the Engine**:
    ```bash
    jupyter notebook universal_analyser.ipynb
    ```
3.  **Run All Cells**: Watch as the Autopilot discovers, cleans, and visualizes your dataset.

---

## 🗺️ Future Roadmap
- [ ] **LLM Integration**: Natural language querying for custom chart generation.
- [ ] **Auto-Forecasting**: Integrated ARIMA/Prophet models for time-series prediction.
- [ ] **Multi-Format Support**: Direct ingestion of Parquet and Excel files.

---

## 🏛️ Legacy Context
This project was originally built as the **AtliQ Sales Insights** platform (PowerBI + SQL). For documentation related to the original implementation, see:
*   [Legacy Documentation](readme/Atliq_Hardware_Legacy.md)

---

Developed with ❤️ by **DIYA PANJWANI**
