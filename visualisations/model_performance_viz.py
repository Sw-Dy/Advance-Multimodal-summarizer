import os
import matplotlib
# Set the backend to Agg (non-interactive) to ensure plots are saved correctly
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import json
from pathlib import Path
import re
import sys

# Add parent directory to path to import from text_summariser and check_score
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Don't import from check_score.py directly as it prompts for input
# We'll implement our own versions of these functions if needed

# Define models available in the system
MODELS = {
    "t5-small": "T5 Small",
    "bart-large": "BART Large",
    "distilbart": "DistilBART",
    "pegasus": "Pegasus"
}

# Function to collect results from the results directory
def collect_results_data():
    # Try to find results directory using both relative and absolute paths
    results_dir = Path("../results")
    if not results_dir.exists():
        # Try absolute path
        results_dir = Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) / "results"
    
    if not results_dir.exists():
        print(f"Results directory not found at {results_dir}")
        return None
    
    data = []
    
    # Iterate through all result directories
    for result_dir in results_dir.iterdir():
        if result_dir.is_dir():
            json_file = result_dir / "summary.json"
            if json_file.exists():
                try:
                    with open(json_file, 'r') as f:
                        result_data = json.load(f)
                        
                    # Extract model name if available
                    model_name = result_data.get("model", "unknown")
                    
                    # Extract metrics if available
                    metrics = result_data.get("metrics", {})
                    
                    # Add to dataset
                    data.append({
                        "id": result_dir.name,
                        "model": model_name,
                        "compression_ratio": metrics.get("compression_ratio", 0),
                        "rouge1": metrics.get("rouge1", 0),
                        "rouge2": metrics.get("rouge2", 0),
                        "rougeL": metrics.get("rougeL", 0),
                        "bert_score": metrics.get("bert_score", 0),
                        "meteor": metrics.get("meteor", 0),
                        "perplexity": metrics.get("perplexity", 0),
                        "cosine_similarity": metrics.get("cosine_similarity", 0),
                        "processing_time": metrics.get("processing_time", 0),
                        "input_type": result_data.get("input_type", "unknown"),
                        "input_length": result_data.get("input_length", 0),
                    })
                except Exception as e:
                    print(f"Error processing {json_file}: {e}")
    
    return pd.DataFrame(data) if data else None

# Function to generate model comparison bar chart
def plot_model_comparison(df):
    if df is None or df.empty:
        print("No data available for visualization")
        return
    
    # Group by model and calculate mean of metrics
    model_metrics = df.groupby('model').agg({
        'rouge1': 'mean',
        'rouge2': 'mean',
        'rougeL': 'mean',
        'bert_score': 'mean',
        'meteor': 'mean',
        'processing_time': 'mean',
        'compression_ratio': 'mean'
    }).reset_index()
    
    # Set up the figure
    plt.figure(figsize=(14, 10))
    
    # Plot ROUGE scores
    plt.subplot(2, 2, 1)
    rouge_data = model_metrics.melt(
        id_vars=['model'],
        value_vars=['rouge1', 'rouge2', 'rougeL'],
        var_name='ROUGE Type',
        value_name='Score'
    )
    sns.barplot(x='model', y='Score', hue='ROUGE Type', data=rouge_data)
    plt.title('ROUGE Scores by Model')
    plt.xlabel('Model')
    plt.ylabel('Score')
    plt.ylim(0, 1)
    plt.xticks(rotation=45)
    
    # Plot other metrics
    plt.subplot(2, 2, 2)
    # Check which metrics are available in the dataframe
    available_metrics = [metric for metric in ['bert_score', 'meteor', 'cosine_similarity'] 
                        if metric in model_metrics.columns]
    
    if available_metrics:
        other_metrics = model_metrics.melt(
            id_vars=['model'],
            value_vars=available_metrics,
            var_name='Metric',
            value_name='Score'
        )
        sns.barplot(x='model', y='Score', hue='Metric', data=other_metrics)
    else:
        plt.text(0.5, 0.5, 'No semantic similarity metrics available', 
                horizontalalignment='center', verticalalignment='center')

    plt.title('Semantic Similarity Metrics by Model')
    plt.xlabel('Model')
    plt.ylabel('Score')
    plt.ylim(0, 1)
    plt.xticks(rotation=45)
    
    # Plot processing time
    plt.subplot(2, 2, 3)
    sns.barplot(x='model', y='processing_time', data=model_metrics)
    plt.title('Processing Time by Model')
    plt.xlabel('Model')
    plt.ylabel('Time (seconds)')
    plt.xticks(rotation=45)
    
    # Plot compression ratio
    plt.subplot(2, 2, 4)
    sns.barplot(x='model', y='compression_ratio', data=model_metrics)
    plt.title('Compression Ratio by Model')
    plt.xlabel('Model')
    plt.ylabel('Compression Ratio (%)')
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig('model_comparison.png')
    plt.close()

# Function to generate heatmap of metrics correlation
def plot_metrics_correlation(df):
    if df is None or df.empty:
        print("No data available for visualization")
        return
    
    # Select only numeric columns for correlation
    numeric_cols = ['rouge1', 'rouge2', 'rougeL', 'bert_score', 'meteor', 
                   'perplexity', 'cosine_similarity', 'compression_ratio', 
                   'processing_time', 'input_length']
    
    # Filter columns that exist in the dataframe
    available_cols = [col for col in numeric_cols if col in df.columns]
    
    if not available_cols:
        print("No numeric columns available for correlation analysis")
        return
    
    # Calculate correlation matrix
    corr_matrix = df[available_cols].corr()
    
    # Plot heatmap
    plt.figure(figsize=(12, 10))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1, center=0)
    plt.title('Correlation Between Metrics')
    plt.tight_layout()
    plt.savefig('metrics_correlation.png')
    plt.close()

# Function to plot performance by input type
def plot_performance_by_input_type(df):
    if df is None or df.empty or 'input_type' not in df.columns:
        print("No input type data available for visualization")
        return
    
    # Group by input type and model, then calculate mean of metrics
    input_type_metrics = df.groupby(['input_type', 'model']).agg({
        'rouge1': 'mean',
        'processing_time': 'mean',
        'compression_ratio': 'mean'
    }).reset_index()
    
    # Plot ROUGE-1 by input type and model
    plt.figure(figsize=(12, 8))
    sns.barplot(x='input_type', y='rouge1', hue='model', data=input_type_metrics)
    plt.title('ROUGE-1 Score by Input Type and Model')
    plt.xlabel('Input Type')
    plt.ylabel('ROUGE-1 Score')
    plt.ylim(0, 1)
    plt.xticks(rotation=45)
    plt.legend(title='Model')
    plt.tight_layout()
    plt.savefig('performance_by_input_type.png')
    plt.close()

# Function to plot performance by document length
def plot_performance_by_length(df):
    if df is None or df.empty or 'input_length' not in df.columns:
        print("No input length data available for visualization")
        return
    
    # Create length categories
    df['length_category'] = pd.cut(
        df['input_length'], 
        bins=[0, 500, 1000, 2000, 5000, float('inf')],
        labels=['Very Short', 'Short', 'Medium', 'Long', 'Very Long']
    )
    
    # Group by length category and model
    length_metrics = df.groupby(['length_category', 'model']).agg({
        'rouge1': 'mean',
        'processing_time': 'mean'
    }).reset_index()
    
    # Plot ROUGE-1 by document length
    plt.figure(figsize=(12, 10))
    
    plt.subplot(2, 1, 1)
    sns.lineplot(x='length_category', y='rouge1', hue='model', 
                 markers=True, dashes=False, data=length_metrics)
    plt.title('ROUGE-1 Score by Document Length')
    plt.xlabel('Document Length')
    plt.ylabel('ROUGE-1 Score')
    plt.ylim(0, 1)
    
    plt.subplot(2, 1, 2)
    sns.lineplot(x='length_category', y='processing_time', hue='model', 
                 markers=True, dashes=False, data=length_metrics)
    plt.title('Processing Time by Document Length')
    plt.xlabel('Document Length')
    plt.ylabel('Processing Time (seconds)')
    plt.yscale('log')  # Log scale for better visualization
    
    plt.tight_layout()
    plt.savefig('performance_by_length.png')
    plt.close()

# Main function to run all visualizations
def main():
    print("Generating summarization model performance visualizations...")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
    
    # Collect data
    df = collect_results_data()
    
    if df is not None and not df.empty:
        # Generate visualizations
        plot_model_comparison(df)
        plot_metrics_correlation(df)
        plot_performance_by_input_type(df)
        plot_performance_by_length(df)
        
        print("Visualizations generated successfully!")
        print("Files created:")
        print("  - model_comparison.png")
        print("  - metrics_correlation.png")
        print("  - performance_by_input_type.png")
        print("  - performance_by_length.png")
    else:
        print("No data available for visualization. Please run summarization tasks first.")

if __name__ == "__main__":
    main()