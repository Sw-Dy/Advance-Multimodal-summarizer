# Text Summarization Visualizations

This directory contains tools for visualizing the performance and characteristics of text summarization models used in the project.

## Overview

The visualization tools analyze data from summarization runs and generate charts that help understand:

- Performance comparisons between different models (T5, BART, DistilBART, Pegasus)
- Metrics correlations (ROUGE, BERTScore, METEOR, etc.)
- Processing times across different input types and document lengths
- Text characteristics (compression ratios, word distributions, etc.)

## Available Scripts

### 1. `model_performance_viz.py`

Generates visualizations focused on model performance metrics:
- ROUGE scores comparison across models
- Semantic similarity metrics (BERTScore, METEOR, cosine similarity)
- Processing time comparison
- Compression ratio analysis
- Performance by input type (text, PDF, image, audio, video)
- Performance by document length

### 2. `text_analysis_viz.py`

Generates visualizations focused on text characteristics:
- Word count distribution (original vs. summary)
- Word frequency analysis by model
- Compression ratio by input type
- Summary length distribution

### 3. `run_visualizations.py`

Main script that runs both visualization modules with command-line options.

## Usage

```bash
# Run all visualizations
python run_visualizations.py --all

# Run only model performance visualizations
python run_visualizations.py --model-performance

# Run only text analysis visualizations
python run_visualizations.py --text-analysis

# Create sample data for testing visualizations
python run_visualizations.py --sample-data
```

## Generated Visualizations

The scripts will generate the following PNG files in the visualisations directory:

- `model_comparison.png` - Bar charts comparing model performance metrics
- `metrics_correlation.png` - Heatmap showing correlations between different metrics
- `performance_by_input_type.png` - Bar chart of ROUGE scores by input type
- `performance_by_length.png` - Line charts showing performance by document length
- `word_count_distribution.png` - Scatter plot of summary vs. original word counts
- `word_frequency_by_model.png` - Bar charts of top words by model
- `compression_by_input_type.png` - Bar chart of compression ratios by input type
- `summary_length_distribution.png` - Distribution of summary lengths by model

## Requirements

The visualization scripts require the following Python packages:
- matplotlib
- seaborn
- pandas
- numpy
- nltk

These dependencies are included in the project's main requirements.txt file.