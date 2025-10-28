import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches
import matplotlib.patheffects as path_effects
from matplotlib.colors import LinearSegmentedColormap
import os
import textwrap

# Set the style and configure matplotlib for better visuals
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans', 'Bitstream Vera Sans']
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 1.5

# Function to create infographic about text summarization methodology
def create_summarization_methodology_infographic():
    # Create figure and axis - landscape orientation
    fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
    fig.patch.set_facecolor('#f8f9fa')
    ax.set_facecolor('#f8f9fa')
    
    # Remove axes
    ax.axis('off')
    
    # Define methodology steps data
    methodology_steps = [
        {
            'title': 'Text Preprocessing',
            'description': 'Clean and tokenize the input text by removing noise, normalizing case, handling punctuation, and segmenting sentences.',
            'techniques': 'Case normalization, stopword removal, tokenization',
            'icon': '🔍',
            'color': '#3498db',  # Blue
            'light_color': '#e1f0fa'
        },
        {
            'title': 'Text Chunking',
            'description': 'Break down large documents into manageable chunks while preserving sentence boundaries and context.',
            'techniques': 'Sliding windows, sentence-aware chunking',
            'icon': '✂️',
            'color': '#9b59b6',  # Purple
            'light_color': '#f5eef8'
        },
        {
            'title': 'Model Selection',
            'description': 'Choose the appropriate pre-trained summarization model suitable for extractive or abstractive summarization.',
            'techniques': 'BART, T5, PEGASUS, LongT5',
            'icon': '🧠',
            'color': '#2ecc71',  # Green
            'light_color': '#e8f8f5'
        },
        {
            'title': 'Summary Generation',
            'description': 'Generate summaries using the selected model with techniques like beam search, nucleus sampling, etc.',
            'techniques': 'Fluency, factual consistency, coverage',
            'icon': '📝',
            'color': '#e74c3c',  # Red
            'light_color': '#fdedec'
        },
        {
            'title': 'Post-processing',
            'description': 'Polish summaries by fixing grammar, removing repetitions, and restoring structure for coherence.',
            'techniques': 'Normalization, revision phrases, redundancy removal',
            'icon': '✨',
            'color': '#f39c12',  # Orange
            'light_color': '#fef5e7'
        },
        {
            'title': 'Evaluation',
            'description': 'Assess summary quality using metrics like ROUGE, BLEU, and human evaluations for readability and informativeness.',
            'techniques': 'ROUGE, BLEU, human evaluations',
            'icon': '📊',
            'color': '#1abc9c',  # Teal
            'light_color': '#e8f8f5'
        }
    ]
    
    # Add title
    title_text = fig.text(0.5, 0.95, 'Text Summarization Methodology', 
                         fontsize=32, fontweight='bold', ha='center', color='#2c3e50')
    title_text.set_path_effects([path_effects.withStroke(linewidth=3, foreground='white')])
    
    # Add subtitle
    subtitle_text = fig.text(0.5, 0.91, 'A flowchart of the text summarization pipeline', 
                            fontsize=18, ha='center', color='#34495e', style='italic')
    
    # Create a horizontal flow layout for methodology steps
    num_steps = len(methodology_steps)
    step_width = 0.16  # Width of each step box (reduced to prevent overlap)
    step_height = 0.28  # Height of each step box (increased for more text)
    horizontal_spacing = 0.06  # Space between steps (increased for clearer flow)
    
    # Calculate total width needed
    total_width = num_steps * step_width + (num_steps - 1) * horizontal_spacing
    
    # Calculate starting x position to center the flow
    start_x = 0.5 - total_width / 2
    
    # Create step boxes in a horizontal flow
    for i, step in enumerate(methodology_steps):
        # Calculate position for this step
        x = start_x + i * (step_width + horizontal_spacing)
        y = 0.55  # Vertical center position
        
        # Create step box background with shadow effect
        shadow = patches.FancyBboxPatch(
            (x + 0.003, y - step_height/2 - 0.003),
            step_width, step_height,
            boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
            facecolor='#00000022',
            edgecolor='none',
            linewidth=0,
            alpha=0.3,
            transform=fig.transFigure,
            zorder=0
        )
        fig.patches.append(shadow)
        
        # Create step box background
        step_box = patches.FancyBboxPatch(
            (x, y - step_height/2),
            step_width, step_height,
            boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
            facecolor='white',
            edgecolor=step['color'],
            linewidth=3,
            alpha=0.95,
            transform=fig.transFigure,
            zorder=1
        )
        fig.patches.append(step_box)
        
        # Add colored header
        header = patches.FancyBboxPatch(
            (x, y + step_height/2 - 0.06),
            step_width, 0.06,
            boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
            facecolor=step['color'],
            edgecolor=step['color'],
            linewidth=0,
            alpha=0.95,
            transform=fig.transFigure,
            zorder=2
        )
        fig.patches.append(header)
        
        # Add step number with more prominent circle
        step_number = patches.Circle(
            (x + 0.025, y + step_height/2 - 0.03),
            0.022,
            facecolor='white',
            edgecolor=step['color'],
            linewidth=2,
            alpha=1.0,
            transform=fig.transFigure,
            zorder=3
        )
        fig.patches.append(step_number)
        
        # Add step number text
        fig.text(x + 0.025, y + step_height/2 - 0.03, str(i+1), 
                fontsize=14, fontweight='bold', ha='center', va='center', 
                color=step['color'], zorder=4)
        
        # Add icon
        fig.text(x + 0.07, y + step_height/2 - 0.03, step['icon'], 
                fontsize=22, ha='center', va='center', zorder=3)
        
        # Add title
        title = fig.text(x + step_width/2, y + step_height/2 - 0.03, step['title'], 
                        fontsize=14, fontweight='bold', ha='center', va='center', 
                        color='white', zorder=3)
        title.set_path_effects([path_effects.withStroke(linewidth=2, foreground=step['color'])])
        
        # Add description with text wrapping
        wrapped_desc = textwrap.fill(step['description'], width=40)
        fig.text(x + step_width/2, y + 0.02, wrapped_desc, 
                fontsize=10, ha='center', va='center', color='#2c3e50', zorder=3,
                linespacing=1.3)
        
        # Add techniques
        fig.text(x + step_width/2, y - 0.08, step['techniques'], 
                fontsize=9, ha='center', va='center', color='#7f8c8d', 
                style='italic', zorder=3)
        
        # Add arrow to next step (except for the last step)
        if i < num_steps - 1:
            arrow_x = x + step_width
            arrow_y = y
            
            # Create a more prominent arrow with curved path
            arrow = patches.FancyArrowPatch(
                (arrow_x, arrow_y),
                (arrow_x + horizontal_spacing, arrow_y),
                connectionstyle="arc3,rad=0.1",  # Slight curve for visual interest
                arrowstyle="fancy,head_width=14,head_length=14,tail_width=3",
                facecolor=step['color'],  # Match step color for better visual flow
                edgecolor=step['color'],
                linewidth=3,
                alpha=0.8,
                transform=fig.transFigure,
                zorder=0,
                mutation_scale=25  # Larger arrow
            )
            fig.patches.append(arrow)
            
            # Add flow direction text
            flow_text = "→"
            if i == 0:  # Only add 'Flow' text on the first arrow
                flow_text = "Flow →"
            fig.text(arrow_x + horizontal_spacing/2, arrow_y + 0.03, 
                    flow_text, 
                    fontsize=10, ha='center', va='center', 
                    color=step['color'], fontweight='bold', zorder=3)
    
    # Add input/output examples at the bottom with flow direction
    # Create a container box for the input/output section
    io_container = patches.FancyBboxPatch(
        (0.1, 0.12),
        0.8, 0.18,
        boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
        facecolor='#f8f9fa',
        edgecolor='#bdc3c7',
        linewidth=1,
        alpha=0.7,
        transform=fig.transFigure,
        zorder=0
    )
    fig.patches.append(io_container)
    
    # Add section title
    fig.text(0.5, 0.27, "Input → Output Example", 
            fontsize=14, fontweight='bold', ha='center', color='#2c3e50')
    
    # Create input box with shadow
    input_shadow = patches.FancyBboxPatch(
        (0.13, 0.15),
        0.35, 0.12,
        boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
        facecolor='#00000022',
        edgecolor='none',
        linewidth=0,
        alpha=0.3,
        transform=fig.transFigure,
        zorder=1
    )
    fig.patches.append(input_shadow)
    
    input_box = patches.FancyBboxPatch(
        (0.13, 0.15),
        0.35, 0.12,
        boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
        facecolor='#ecf0f1',
        edgecolor='#3498db',  # Blue to match first step
        linewidth=2,
        alpha=0.95,
        transform=fig.transFigure,
        zorder=2
    )
    fig.patches.append(input_box)
    
    # Create output box with shadow
    output_shadow = patches.FancyBboxPatch(
        (0.53, 0.15),
        0.35, 0.12,
        boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
        facecolor='#00000022',
        edgecolor='none',
        linewidth=0,
        alpha=0.3,
        transform=fig.transFigure,
        zorder=1
    )
    fig.patches.append(output_shadow)
    
    output_box = patches.FancyBboxPatch(
        (0.53, 0.15),
        0.35, 0.12,
        boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
        facecolor='#ecf0f1',
        edgecolor='#e74c3c',  # Red to match summary generation step
        linewidth=2,
        alpha=0.95,
        transform=fig.transFigure,
        zorder=2
    )
    fig.patches.append(output_box)
    
    # Add arrow between input and output
    io_arrow = patches.FancyArrowPatch(
        (0.48, 0.21),
        (0.53, 0.21),
        connectionstyle="arc3,rad=0.0",
        arrowstyle="fancy,head_width=14,head_length=14,tail_width=3",
        facecolor='#2c3e50',
        edgecolor='#2c3e50',
        linewidth=2,
        alpha=0.8,
        transform=fig.transFigure,
        zorder=3,
        mutation_scale=25
    )
    fig.patches.append(io_arrow)
    
    # Add input/output labels
    fig.text(0.13, 0.24, "Input Document:", 
            fontsize=12, fontweight='bold', ha='left', color='#3498db')
    
    fig.text(0.53, 0.24, "Output Summary:", 
            fontsize=12, fontweight='bold', ha='left', color='#e74c3c')
    
    # Add example text
    input_text = "Long document with multiple paragraphs containing detailed information about a topic that needs to be condensed into a shorter, more concise version while preserving key information."
    output_text = "Concise summary capturing main points of the document while maintaining readability and coherence."
    
    # Wrap text to fit in boxes
    wrapped_input = textwrap.fill(input_text, width=50)
    fig.text(0.14, 0.21, wrapped_input, 
            fontsize=9, ha='left', va='top', color='#34495e',
            linespacing=1.3)
    
    wrapped_output = textwrap.fill(output_text, width=50)
    fig.text(0.54, 0.21, wrapped_output, 
            fontsize=9, ha='left', va='top', color='#34495e',
            linespacing=1.3)
    
    # Add footer with information
    footer_text = fig.text(0.5, 0.05, 'Text Summarization Methodology - Based on Advanced NLP Techniques', 
                          fontsize=10, ha='center', color='#7f8c8d')
    
    # Save the infographic
    # Ensure we're saving to the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    plt.savefig(os.path.join(script_dir, 'summarization_methodology_infographic.png'), 
               dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.savefig(os.path.join(script_dir, 'summarization_methodology_infographic.svg'), 
               format='svg', bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    
    print(f"Methodology infographic created in: {script_dir}")
    print("Files: summarization_methodology_infographic.png and .svg")

if __name__ == "__main__":
    # Ensure we're in the right directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Create the infographic
    create_summarization_methodology_infographic()