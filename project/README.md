 CPI Network Analyzer

 Video Demo:  https://youtu.be/iDQES045KQI?si=TCaSV21zNjEgtSoa

 Description:
The CPI Network Analyzer is a Python-based data analysis tool designed to visualize and interpret the economic integration of cities in Pakistan based on Consumer Price Index (CPI) data. By analyzing price fluctuations of essential commodities across varying locations, the project constructs similarity networks and computes influence scores for each city.

Key Functionalities:

1.  Data Ingestion & Cleaning:
    - Loads raw CSV data containing market prices.
    - Normalizes city names (e.g., mapping "Islam-abad" to "Islamabad") and standardizes product names.
    - Categorizes hundreds of individual products into 7 major groups (Food Staples, Utilities, etc.) using a fuzzy keyword mapping system.

2.  Network Construction:
    - Uses Cosine Similarity on normalized price vectors to determine how closely two cities' markets are linked.
    - Constructs undirected graphs where nodes are cities and edges represent high price correlation.

3.  Centrality & Influence Analysis:
    - Calculates four key network centrality measures:
        - Degree: Number of direct connections (highly correlated cities).
        - Closeness: How fast price changes might propagate to other cities.
        - Betweenness: Cities acting as bridges between different market clusters.
        - Eigenvector: Connection to other highly influential cities.
    - Aggregates these measures into a single "Influence Score" to rank cities.

4.  Visualization:
    - Heatmaps: Visualizes price similarity matrices and correlation between centrality measures.
    - Network Graphs: Plots the actual city-to-city connections.
    - Hasse Diagrams: Attempts to visualize temporal ordering of influence (if a partial order exists).
    - Interactive Dashboard: Includes a Matplotlib-based interactive slider to adjust weights for different centrality measures dynamically.

This project uses Pandas for data handling, NetworkX for graph algorithms, and Matplotlib/Seaborn for generating high-quality visual reports.
