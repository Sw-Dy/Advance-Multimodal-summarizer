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
from collections import Counter
from nltk.tokenize import word_tokenize
import nltk

# Ensure NLTK data is downloaded
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# Add parent directory to path to import from text_summariser
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Don't import from check_score.py as it prompts for input during import

# Function to collect text data from results
def collect_text_data():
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
            txt_file = result_dir / "summary.txt"
            
            if json_file.exists() and txt_file.exists():
                try:
                    # Load JSON metadata
                    with open(json_file, 'r') as f:
                        result_data = json.load(f)
                    
                    # Load summary text
                    with open(txt_file, 'r', encoding='utf-8') as f:
                        summary_text = f.read()
                    
                    # Extract original text if available
                    original_text = result_data.get("original_text", "")
                    if not original_text and "original_file" in result_data:
                        original_file = result_data.get("original_file", "")
                        if os.path.exists(original_file):
                            with open(original_file, 'r', encoding='utf-8', errors='ignore') as f:
                                original_text = f.read()
                    
                    # Calculate text statistics
                    summary_word_count = len(word_tokenize(summary_text)) if summary_text else 0
                    original_word_count = len(word_tokenize(original_text)) if original_text else 0
                    
                    # Add to dataset
                    data.append({
                        "id": result_dir.name,
                        "model": result_data.get("model", "unknown"),
                        "input_type": result_data.get("input_type", "unknown"),
                        "original_word_count": original_word_count,
                        "summary_word_count": summary_word_count,
                        "compression_ratio": result_data.get("metrics", {}).get("compression_ratio", 0),
                        "summary_text": summary_text,
                        "original_text": original_text
                    })
                except Exception as e:
                    print(f"Error processing {result_dir}: {e}")
    
    return pd.DataFrame(data) if data else None

# Function to plot word count distribution
def plot_word_count_distribution(df):
    if df is None or df.empty:
        print("No data available for visualization")
        return
    
    plt.figure(figsize=(12, 8))
    
    # Create a scatter plot of original vs summary word counts
    plt.scatter(df['original_word_count'], df['summary_word_count'], 
                alpha=0.7, c=df['compression_ratio'], cmap='viridis')
    
    # Add a line representing different compression ratios
    max_words = max(df['original_word_count'].max(), 5000)
    x = np.linspace(0, max_words, 100)
    
    # Plot lines for different compression ratios
    for ratio in [0.5, 0.7, 0.9]:
        plt.plot(x, x * (1-ratio), '--', label=f'{ratio*100}% compression')
    
    plt.colorbar(label='Compression Ratio (%)')
    plt.xlabel('Original Word Count')
    plt.ylabel('Summary Word Count')
    plt.title('Summary Length vs Original Text Length')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('word_count_distribution.png')
    plt.close()

# Function to analyze and visualize word frequency
def plot_word_frequency(df):
    if df is None or df.empty:
        print("No data available for visualization")
        return
    
    # Combine all summary texts by model
    model_summaries = df.groupby('model')['summary_text'].apply(' '.join).reset_index()
    
    plt.figure(figsize=(15, 10))
    
    # For each model, create a word frequency plot
    for i, (model, text) in enumerate(zip(model_summaries['model'], model_summaries['summary_text'])):
        # Tokenize and count words
        words = word_tokenize(text.lower())
        word_freq = Counter(words)
        
        # Remove common stopwords and punctuation
        common_words = set(['the', 'and', 'a', 'to', 'of', 'in', 'is', 'that', 'it', 'for',
                           '.', ',', ':', ';', '"', "'", '(', ')', '[', ']', '{', '}'])
        word_freq = {word: count for word, count in word_freq.items() 
                    if word not in common_words and len(word) > 2}
        
        # Get top words
        top_words = dict(sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:15])
        
        # Plot
        plt.subplot(2, 2, i+1)
        sns.barplot(x=list(top_words.values()), y=list(top_words.keys()), palette='viridis')
        plt.title(f'Top Words in {model} Summaries')
        plt.xlabel('Frequency')
        plt.tight_layout()
    
    plt.savefig('word_frequency_by_model.png')
    plt.close()

# Function to visualize compression ratio by input type
def plot_compression_by_input_type(df):
    if df is None or df.empty or 'input_type' not in df.columns:
        print("No input type data available for visualization")
        return
    
    plt.figure(figsize=(12, 6))
    
    # Group by input type and model
    compression_data = df.groupby(['input_type', 'model'])['compression_ratio'].mean().reset_index()
    
    # Create the plot
    sns.barplot(x='input_type', y='compression_ratio', hue='model', data=compression_data)
    plt.title('Average Compression Ratio by Input Type and Model')
    plt.xlabel('Input Type')
    plt.ylabel('Compression Ratio (%)')
    plt.ylim(0, 100)
    plt.xticks(rotation=45)
    plt.legend(title='Model')
    plt.tight_layout()
    plt.savefig('compression_by_input_type.png')
    plt.close()

# Function to visualize summary length distribution
def plot_summary_length_distribution(df):
    if df is None or df.empty:
        print("No data available for visualization")
        return
    
    plt.figure(figsize=(12, 6))
    
    # Create bins for summary word counts
    bins = [0, 50, 100, 200, 300, 500, 1000, float('inf')]
    labels = ['0-50', '51-100', '101-200', '201-300', '301-500', '501-1000', '1000+']    
    df['summary_length_category'] = pd.cut(df['summary_word_count'], bins=bins, labels=labels)
    
    # Count summaries in each length category by model
    length_dist = df.groupby(['model', 'summary_length_category']).size().reset_index(name='count')
    
    # Create the plot
    sns.barplot(x='summary_length_category', y='count', hue='model', data=length_dist)
    plt.title('Distribution of Summary Lengths by Model')
    plt.xlabel('Summary Length (words)')
    plt.ylabel('Number of Summaries')
    plt.xticks(rotation=45)
    plt.legend(title='Model')
    plt.tight_layout()
    plt.savefig('summary_length_distribution.png')
    plt.close()

# Main function to run all text analysis visualizations
def main():
    print("Generating text analysis visualizations...")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
    
    # Collect data
    df = collect_text_data()
    
    if df is not None and not df.empty:
        # Generate visualizations
        plot_word_count_distribution(df)
        plot_word_frequency(df)
        plot_compression_by_input_type(df)
        plot_summary_length_distribution(df)
        
        print("Text analysis visualizations generated successfully!")
        print("Files created:")
        print("  - word_count_distribution.png")
        print("  - word_frequency_by_model.png")
        print("  - compression_by_input_type.png")
        print("  - summary_length_distribution.png")
    else:
        print("No data available for visualization. Please run summarization tasks first.")

if __name__ == "__main__":
    main()