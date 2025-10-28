import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# Define our model's scores
our_model_scores = {
    'ROUGE-1 F1': 0.16694772344013492,
    'ROUGE-2 F1': 0.097972972972973,
    'ROUGE-L F1': 0.14502529510961215,
    'BERTScore Precision': 0.8514893054962158,
    'BERTScore Recall': 0.8278589248657227,
    'BERTScore F1': 0.8395078778266907,
    'METEOR Score': 0.0665,
    'Perplexity Score': 214.1330,  # Lower is better
    'Cosine Similarity Score': 0.2654,  # Higher is better
    'Similarity Matrix Score': 0.2654  # Higher is better
}

# Define average scores from standard models (hypothetical values for comparison)
standard_models_scores = {
    'ROUGE-1 F1': 0.14,
    'ROUGE-2 F1': 0.085,
    'ROUGE-L F1': 0.13,
    'BERTScore Precision': 0.82,
    'BERTScore Recall': 0.79,
    'BERTScore F1': 0.805,
    'METEOR Score': 0.06,
    'Perplexity Score': 245.5,  # Lower is better
    'Cosine Similarity Score': 0.23,  # Higher is better
    'Similarity Matrix Score': 0.24  # Higher is better
}

# Create a figure with one subplot (we'll only use the comparison bar graph)
fig, ax = plt.subplots(figsize=(16, 10))

# Prepare data for the comparison bar graph
metrics = list(our_model_scores.keys())
our_scores = list(our_model_scores.values())
standard_scores = list(standard_models_scores.values())

# Create a copy of the data with scaled perplexity scores for visualization
our_scores_scaled = our_scores.copy()
standard_scores_scaled = standard_scores.copy()

# Find the index of Perplexity Score
perplexity_idx = metrics.index('Perplexity Score')

# Scale down perplexity scores to be in a similar range as other metrics
# Using log scale to make it more comparable
our_scores_scaled[perplexity_idx] = np.log10(our_scores[perplexity_idx]) / 2
standard_scores_scaled[perplexity_idx] = np.log10(standard_scores[perplexity_idx]) / 2

# Create a DataFrame for the comparison bar graph
data = []
for i, metric in enumerate(metrics):
    # Use scaled values for perplexity, original values for other metrics
    if metric == 'Perplexity Score':
        data.append({'Metric': metric, 'Score': our_scores_scaled[i], 'Model': 'Our Model', 'Original_Score': our_scores[i]})
        data.append({'Metric': metric, 'Score': standard_scores_scaled[i], 'Model': 'Standard Models (Avg)', 'Original_Score': standard_scores[i]})
    else:
        data.append({'Metric': metric, 'Score': our_scores[i], 'Model': 'Our Model', 'Original_Score': our_scores[i]})
        data.append({'Metric': metric, 'Score': standard_scores[i], 'Model': 'Standard Models (Avg)', 'Original_Score': standard_scores[i]})

df = pd.DataFrame(data)

# Add a column for color coding based on metric type
def get_category(metric_name):
    if 'ROUGE' in metric_name:
        return 'ROUGE'
    elif 'BERTScore' in metric_name:
        return 'BERTScore'
    elif 'Perplexity' in metric_name:
        return 'Perplexity'
    elif 'METEOR' in metric_name:
        return 'METEOR'
    elif 'Similarity' in metric_name:
        return 'Similarity'
    else:
        return 'Other'

df['Category'] = df['Metric'].apply(get_category)

# Create the bar graph
sns.barplot(x='Metric', y='Score', hue='Model', data=df, ax=ax)
ax.set_title('Our Model vs. Standard Models Comparison', fontsize=16)
ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
ax.grid(axis='y', linestyle='--', alpha=0.7)
ax.legend(title='', loc='upper right')

# Add annotations for metrics where lower is better
perplexity_idx = metrics.index('Perplexity Score')
ax.annotate('Lower is better\n(Perplexity scaled down,\nactual: {:.2f} vs {:.2f})'.format(
            our_model_scores['Perplexity Score'], standard_models_scores['Perplexity Score']), 
            xy=(perplexity_idx, min(our_scores_scaled[perplexity_idx], standard_scores_scaled[perplexity_idx])),
            xytext=(perplexity_idx, min(our_scores_scaled[perplexity_idx], standard_scores_scaled[perplexity_idx]) - 0.1),
            arrowprops=dict(facecolor='black', shrink=0.05),
            ha='center',
            fontsize=8)

# Add annotations for metrics where higher is better
for metric in ['Cosine Similarity Score', 'Similarity Matrix Score', 'BERTScore F1', 'BERTScore Precision', 'BERTScore Recall']:
    if metric in metrics:
        idx = metrics.index(metric)
        ax.annotate('Higher is better', 
                    xy=(idx, max(our_model_scores[metric], standard_models_scores[metric])),
                    xytext=(idx, max(our_model_scores[metric], standard_models_scores[metric]) + 0.05),
                    arrowprops=dict(facecolor='black', shrink=0.05),
                    ha='center',
                    fontsize=8)

# Add color bands to group similar metrics
for i, metric in enumerate(metrics):
    if 'ROUGE' in metric:
        ax.axvspan(i-0.4, i+0.4, alpha=0.1, color='blue')
    elif 'BERTScore' in metric:
        ax.axvspan(i-0.4, i+0.4, alpha=0.1, color='green')
    elif 'Similarity' in metric:
        ax.axvspan(i-0.4, i+0.4, alpha=0.1, color='orange')

# Adjust layout and save
plt.tight_layout()
plt.savefig('d:\\summarise\\score_visualization.png', dpi=300, bbox_inches='tight')

print("Visualization saved as 'score_visualization.png'")

# Show the plot
plt.show()