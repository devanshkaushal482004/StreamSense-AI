import matplotlib.pyplot as plt
import seaborn as sns
import os
from data_ingestion import load_data
from model import train_models

IMAGE_DIR = os.path.join(os.path.dirname(__file__), 'images')
if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR)

def generate_eda():
    """Generates EDA visualizations."""
    df = load_data()
    
    # 1. EDA Investigation Visualization
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='country', y='revenue', data=df)
    plt.title('Revenue Distribution by Country')
    plt.savefig(os.path.join(IMAGE_DIR, 'eda_revenue_by_country.png'))
    plt.close()
    
    # 2. Model Comparison Visualization
    results = train_models()
    plt.figure(figsize=(8, 5))
    models = ['Baseline (Mean)', 'Random Forest']
    rmse_scores = [results['base_rmse'], results['rf_rmse']]
    
    sns.barplot(x=models, y=rmse_scores)
    plt.title('Model Comparison: RMSE (Lower is better)')
    plt.ylabel('RMSE')
    plt.savefig(os.path.join(IMAGE_DIR, 'model_comparison.png'))
    plt.close()
    
    print(f"Visualizations saved in {IMAGE_DIR}")

if __name__ == "__main__":
    generate_eda()
