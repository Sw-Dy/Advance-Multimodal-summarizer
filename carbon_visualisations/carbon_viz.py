import sys
import os
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Add parent directory to path to import carbon_emissions module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from carbon_emissions import (
    calculate_model_emissions, 
    calculate_operation_emissions,
    calculate_total_emissions,
    get_device_info,
    estimate_annual_emissions,
    MODEL_ENERGY_CONSUMPTION,
    OPERATION_ENERGY
)

# Set style for visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

# Create output directory if it doesn't exist
output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs')
os.makedirs(output_dir, exist_ok=True)

def visualize_model_emissions():
    """Visualize emissions for different models with varying input lengths"""
    # Define input lengths to test
    input_lengths = [1000, 5000, 10000, 50000, 100000]
    
    # Get emissions for each model at different input lengths
    models = list(MODEL_ENERGY_CONSUMPTION.keys())
    device_info = get_device_info()
    device = device_info['device']
    
    # Create dataframe to store results
    results = []
    
    for model in models:
        for length in input_lengths:
            emission_data = calculate_model_emissions(model, length, device)
            results.append({
                'model': model,
                'input_length': length,
                'energy_wh': emission_data['energy_wh'],
                'emissions_g': emission_data['emissions_g']
            })
    
    df = pd.DataFrame(results)
    
    # Plot emissions by model and input length
    plt.figure(figsize=(14, 8))
    ax = sns.lineplot(x='input_length', y='emissions_g', hue='model', data=df, marker='o')
    plt.title(f'Carbon Emissions by Model and Input Length (Device: {device_info["name"]})')
    plt.xlabel('Input Length (characters)')
    plt.ylabel('Carbon Emissions (g CO2eq)')
    plt.xscale('log')
    plt.grid(True, alpha=0.3)
    plt.legend(title='Model')
    
    # Save the figure
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'model_emissions_by_length.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'model_emissions_by_length.svg'), format='svg')
    plt.close()
    
    # Create bar chart comparing models at fixed input length
    fixed_length = 10000
    fixed_length_df = df[df['input_length'] == fixed_length]
    
    plt.figure(figsize=(12, 6))
    ax = sns.barplot(x='model', y='emissions_g', data=fixed_length_df)
    plt.title(f'Carbon Emissions by Model for {fixed_length} Character Input')
    plt.xlabel('Model')
    plt.ylabel('Carbon Emissions (g CO2eq)')
    plt.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on top of bars
    for i, p in enumerate(ax.patches):
        ax.annotate(f'{p.get_height():.4f}g', 
                    (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'model_emissions_comparison.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'model_emissions_comparison.svg'), format='svg')
    plt.close()

def visualize_operation_emissions():
    """Visualize emissions for different operations"""
    # Define durations to test
    durations = [0, 1, 5, 10, 30, 60]  # seconds
    
    # Get emissions for each operation at different durations
    operations = list(OPERATION_ENERGY.keys())
    
    # Create dataframe to store results
    results = []
    
    for operation in operations:
        for duration in durations:
            emission_data = calculate_operation_emissions(operation, duration)
            results.append({
                'operation': operation,
                'duration': duration,
                'energy_wh': emission_data['energy_wh'],
                'emissions_g': emission_data['emissions_g']
            })
    
    df = pd.DataFrame(results)
    
    # Plot emissions by operation and duration
    plt.figure(figsize=(14, 8))
    ax = sns.lineplot(x='duration', y='emissions_g', hue='operation', data=df, marker='o')
    plt.title('Carbon Emissions by Operation and Duration')
    plt.xlabel('Duration (seconds)')
    plt.ylabel('Carbon Emissions (g CO2eq)')
    plt.grid(True, alpha=0.3)
    plt.legend(title='Operation', bbox_to_anchor=(1.05, 1), loc='upper left')
    
    # Save the figure
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'operation_emissions_by_duration.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'operation_emissions_by_duration.svg'), format='svg')
    plt.close()
    
    # Create bar chart comparing operations at fixed duration
    fixed_duration = 10  # seconds
    fixed_duration_df = df[df['duration'] == fixed_duration]
    
    plt.figure(figsize=(14, 6))
    ax = sns.barplot(x='operation', y='emissions_g', data=fixed_duration_df)
    plt.title(f'Carbon Emissions by Operation for {fixed_duration} Second Duration')
    plt.xlabel('Operation')
    plt.ylabel('Carbon Emissions (g CO2eq)')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on top of bars
    for i, p in enumerate(ax.patches):
        ax.annotate(f'{p.get_height():.6f}g', 
                    (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'operation_emissions_comparison.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'operation_emissions_comparison.svg'), format='svg')
    plt.close()

def visualize_annual_emissions():
    """Visualize estimated annual emissions for different usage patterns"""
    # Define usage patterns to test
    daily_usages = [0.5, 1, 2, 4, 8]  # hours per day
    models = list(MODEL_ENERGY_CONSUMPTION.keys())
    avg_input_length = 10000  # characters
    
    # Create dataframe to store results
    results = []
    
    for model in models:
        for usage in daily_usages:
            emission_data = estimate_annual_emissions(usage, model, avg_input_length)
            results.append({
                'model': model,
                'daily_usage': usage,
                'daily_emissions_g': emission_data['daily_emissions_g'],
                'annual_emissions_kg': emission_data['annual_emissions_kg'],
                'trees_required': emission_data['trees_required']
            })
    
    df = pd.DataFrame(results)
    
    # Plot annual emissions by model and daily usage
    plt.figure(figsize=(14, 8))
    ax = sns.lineplot(x='daily_usage', y='annual_emissions_kg', hue='model', data=df, marker='o')
    plt.title('Annual Carbon Emissions by Model and Daily Usage')
    plt.xlabel('Daily Usage (hours)')
    plt.ylabel('Annual Carbon Emissions (kg CO2eq)')
    plt.grid(True, alpha=0.3)
    plt.legend(title='Model')
    
    # Save the figure
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'annual_emissions_by_usage.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'annual_emissions_by_usage.svg'), format='svg')
    plt.close()
    
    # Create bar chart comparing trees required for different models at fixed usage
    fixed_usage = 2  # hours per day
    fixed_usage_df = df[df['daily_usage'] == fixed_usage]
    
    plt.figure(figsize=(12, 6))
    ax = sns.barplot(x='model', y='trees_required', data=fixed_usage_df)
    plt.title(f'Trees Required to Offset Annual Emissions ({fixed_usage} hours daily usage)')
    plt.xlabel('Model')
    plt.ylabel('Number of Trees')
    plt.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on top of bars
    for i, p in enumerate(ax.patches):
        ax.annotate(f'{p.get_height():.4f}', 
                    (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'trees_required_by_model.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'trees_required_by_model.svg'), format='svg')
    plt.close()

def visualize_workflow_emissions():
    """Visualize emissions for a typical summarization workflow"""
    # Define a typical workflow with operations and durations
    workflow = [
        {"operation_type": "text_preprocessing", "duration_seconds": 0.5},
        {"operation_type": "pdf_extraction", "duration_seconds": 2.0},
        {"operation_type": "translation", "duration_seconds": 3.0},
        {"operation_type": "keyword_extraction", "duration_seconds": 1.0},
        {"operation_type": "entity_recognition", "duration_seconds": 1.5},
        {"operation_type": "sentiment_analysis", "duration_seconds": 1.0},
        {"operation_type": "topic_classification", "duration_seconds": 1.0},
        {"operation_type": "readability_analysis", "duration_seconds": 0.5},
        {"operation_type": "file_saving", "duration_seconds": 0.2}
    ]
    
    # Calculate emissions for each operation
    operations_data = []
    for op in workflow:
        emission_data = calculate_operation_emissions(op["operation_type"], op["duration_seconds"])
        emission_data["operation_name"] = op["operation_type"]
        emission_data["duration_seconds"] = op["duration_seconds"]
        operations_data.append(emission_data)
    
    # Add model inference emissions
    models = ["bart-large", "t5-small", "t5-3b"]
    input_length = 10000
    device_info = get_device_info()
    
    for model in models:
        model_emission = calculate_model_emissions(model, input_length, device_info["device"])
        model_emission["operation_name"] = f"{model}_inference"
        model_emission["duration_seconds"] = 5.0  # Assumed duration
        operations_data.append(model_emission)
    
    # Calculate total emissions
    total_data = calculate_total_emissions(operations_data)
    
    # Create dataframe for visualization
    df = pd.DataFrame(operations_data)
    
    # Sort by emissions
    df = df.sort_values(by='emissions_g', ascending=False)
    
    # Create bar chart of emissions by operation
    plt.figure(figsize=(14, 8))
    ax = sns.barplot(x='operation_name', y='emissions_g', data=df)
    plt.title('Carbon Emissions by Operation in Summarization Workflow')
    plt.xlabel('Operation')
    plt.ylabel('Carbon Emissions (g CO2eq)')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on top of bars
    for i, p in enumerate(ax.patches):
        ax.annotate(f'{p.get_height():.6f}g', 
                    (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'workflow_emissions_by_operation.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'workflow_emissions_by_operation.svg'), format='svg')
    plt.close()
    
    # Create pie chart of emissions by operation
    plt.figure(figsize=(12, 12))
    plt.pie(df['emissions_g'], labels=df['operation_name'], autopct='%1.1f%%', 
            startangle=90, shadow=False, explode=[0.05] * len(df))
    plt.title('Proportion of Carbon Emissions by Operation')
    plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'workflow_emissions_pie_chart.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'workflow_emissions_pie_chart.svg'), format='svg')
    plt.close()
    
    # Create summary visualization
    plt.figure(figsize=(10, 6))
    summary_data = {
        'Total Emissions (g CO2)': total_data['total_emissions_g'],
        'Energy Consumption (Wh)': total_data['total_energy_wh'],
        'Trees Required (yearly)': total_data['trees_required'],
        'Car Travel Equivalent (km)': total_data['car_km_equivalent']
    }
    
    # Create horizontal bar chart
    ax = sns.barplot(y=list(summary_data.keys()), x=list(summary_data.values()), orient='h')
    plt.title('Summary of Environmental Impact')
    plt.xlabel('Value')
    plt.grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for i, p in enumerate(ax.patches):
        ax.annotate(f'{p.get_width():.6f}', 
                    (p.get_width(), p.get_y() + p.get_height() / 2),
                    ha='left', va='center', fontsize=10, xytext=(5, 0), 
                    textcoords='offset points')
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'environmental_impact_summary.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'environmental_impact_summary.svg'), format='svg')
    plt.close()

def create_comparison_dashboard():
    """Create a dashboard comparing different input types and models"""
    # Define input types and their average lengths
    input_types = {
        'Text (1 page)': 3000,
        'PDF (5 pages)': 15000,
        'Image (OCR)': 1000,
        'Audio (1 min)': 1500,
        'Video (1 min)': 1500
    }
    
    # Define models to compare
    models = ['t5-small', 'bart-large', 't5-3b']
    
    # Create dataframe to store results
    results = []
    device_info = get_device_info()
    
    for input_type, length in input_types.items():
        for model in models:
            emission_data = calculate_model_emissions(model, length, device_info['device'])
            results.append({
                'input_type': input_type,
                'model': model,
                'emissions_g': emission_data['emissions_g']
            })
    
    df = pd.DataFrame(results)
    
    # Create grouped bar chart
    plt.figure(figsize=(14, 8))
    ax = sns.barplot(x='input_type', y='emissions_g', hue='model', data=df)
    plt.title('Carbon Emissions by Input Type and Model')
    plt.xlabel('Input Type')
    plt.ylabel('Carbon Emissions (g CO2eq)')
    plt.grid(True, alpha=0.3, axis='y')
    plt.legend(title='Model')
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'emissions_by_input_type_and_model.png'), dpi=300)
    plt.savefig(os.path.join(output_dir, 'emissions_by_input_type_and_model.svg'), format='svg')
    plt.close()

def main():
    """Generate all visualizations"""
    print("Generating carbon emission visualizations...")
    
    # Print device information
    device_info = get_device_info()
    print(f"Device: {device_info['name']} ({device_info['device']})")
    
    # Generate visualizations
    visualize_model_emissions()
    visualize_operation_emissions()
    visualize_annual_emissions()
    visualize_workflow_emissions()
    create_comparison_dashboard()
    
    print(f"Visualizations saved to {output_dir}")

if __name__ == "__main__":
    main()