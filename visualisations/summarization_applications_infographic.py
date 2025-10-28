import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches
import matplotlib.patheffects as path_effects
from matplotlib.colors import LinearSegmentedColormap
import os

# Set the style and configure matplotlib for better visuals
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans', 'Bitstream Vera Sans']
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 1.5

# Function to create infographic about text summarization applications
def create_summarization_applications_infographic():
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(16, 12), dpi=100)
    fig.patch.set_facecolor('#f8f9fa')
    ax.set_facecolor('#f8f9fa')
    
    # Remove axes
    ax.axis('off')
    
    # Define application data
    applications = [
        {
            'title': 'AI-powered News Summarization',
            'description': 'Converts lengthy news articles into concise summaries.',
            'examples': 'Used by Google News AI and Apple News.',
            'icon': '📰',
            'color': '#3498db',  # Blue
            'light_color': '#e1f0fa'
        },
        {
            'title': 'Academic Research Summarization',
            'description': 'Helps students and researchers process large research papers.',
            'examples': 'Applications: Semantic Scholar, SciSpace, Research Rabbit.',
            'icon': '🔬',
            'color': '#9b59b6',  # Purple
            'light_color': '#f5eef8'
        },
        {
            'title': 'AI-based Transcription Services',
            'description': 'Converts audio lectures into text for accessibility.',
            'examples': 'Used in platforms like Otter.ai, Sonix.ai.',
            'icon': '🎙️',
            'color': '#2ecc71',  # Green
            'light_color': '#e8f8f5'
        },
        {
            'title': 'Legal and Financial Document Processing',
            'description': 'Summarizes contracts and financial reports.',
            'examples': 'Used in LexisNexis and Bloomberg AI.',
            'icon': '⚖️',
            'color': '#e74c3c',  # Red
            'light_color': '#fdedec'
        },
        {
            'title': 'Multilingual Translation & Summarization',
            'description': 'Used in Google Translate, DeepL for multilingual processing.',
            'examples': '',
            'icon': '🌐',
            'color': '#f39c12',  # Orange
            'light_color': '#fef5e7'
        }
    ]
    
    # Add title
    title_text = fig.text(0.5, 0.95, 'Text Summarization Applications', 
                         fontsize=32, fontweight='bold', ha='center', color='#2c3e50')
    title_text.set_path_effects([path_effects.withStroke(linewidth=3, foreground='white')])
    
    # Add subtitle
    subtitle_text = fig.text(0.5, 0.91, 'Key industry applications of AI-powered text summarization technology', 
                            fontsize=18, ha='center', color='#34495e', style='italic')
    
    # Calculate positions for application cards
    num_apps = len(applications)
    card_width = 0.8 / 3  # 3 cards per row max
    card_height = 0.25
    horizontal_spacing = 0.1
    vertical_spacing = 0.05
    
    # Determine layout (2 rows: 3 cards on top, 2 cards on bottom)
    positions = [
        # Top row (3 cards)
        (0.5 - card_width - horizontal_spacing, 0.65),
        (0.5, 0.65),
        (0.5 + card_width + horizontal_spacing, 0.65),
        # Bottom row (2 cards)
        (0.5 - card_width/2 - horizontal_spacing/2, 0.35),
        (0.5 + card_width/2 + horizontal_spacing/2, 0.35)
    ]
    
    # Create application cards
    for i, app in enumerate(applications):
        x, y = positions[i]
        
        # Create card background
        card = patches.FancyBboxPatch(
            (x - card_width/2, y - card_height/2),
            card_width, card_height,
            boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
            facecolor='white',
            edgecolor=app['color'],
            linewidth=3,
            alpha=0.95,
            transform=fig.transFigure,
            zorder=1
        )
        fig.patches.append(card)
        
        # Add colored header
        header = patches.FancyBboxPatch(
            (x - card_width/2, y + card_height/2 - 0.06),
            card_width, 0.06,
            boxstyle=patches.BoxStyle("round", pad=0.02, rounding_size=0.05),
            facecolor=app['color'],
            edgecolor=app['color'],
            linewidth=0,
            alpha=0.95,
            transform=fig.transFigure,
            zorder=2
        )
        fig.patches.append(header)
        
        # Add icon
        fig.text(x - card_width/2 + 0.02, y + card_height/2 - 0.03, app['icon'], 
                fontsize=24, ha='left', va='center', zorder=3)
        
        # Add title
        title = fig.text(x, y + card_height/2 - 0.03, app['title'], 
                        fontsize=16, fontweight='bold', ha='center', va='center', 
                        color='white', zorder=3)
        title.set_path_effects([path_effects.withStroke(linewidth=2, foreground=app['color'])])
        
        # Add description
        fig.text(x, y + 0.03, app['description'], 
                fontsize=14, ha='center', va='center', color='#2c3e50', zorder=3,
                wrap=True)
        
        # Add examples
        fig.text(x, y - 0.05, app['examples'], 
                fontsize=12, ha='center', va='center', color='#7f8c8d', 
                style='italic', zorder=3, wrap=True)
    
    # Add connecting lines between cards
    # Central node for connections
    central_x, central_y = 0.5, 0.5
    
    # Add central circle
    central_circle = patches.Circle(
        (central_x, central_y), 0.05,
        facecolor='#2c3e50',
        edgecolor='white',
        linewidth=2,
        alpha=0.9,
        transform=fig.transFigure,
        zorder=0
    )
    fig.patches.append(central_circle)
    
    # Add text in central circle
    central_text = fig.text(central_x, central_y, 'AI', 
                           fontsize=16, fontweight='bold', ha='center', va='center', 
                           color='white', zorder=1)
    
    # Connect central node to each card
    for i, (x, y) in enumerate(positions):
        # Calculate connection points
        card_connect_x = x
        card_connect_y = y - card_height/2 if i < 3 else y + card_height/2
        
        # Draw line
        # Draw line
    patches.ConnectionPatch(
    xyA=(xA, yA),
    xyB=(xB, yB),
    coordsA='axes fraction',
    coordsB='axes fraction',
    axesA=ax,
    axesB=ax,
    arrowstyle='-',
    linewidth=2,
    ...
    )



        fig.patches.append(line)
    
    # Add footer with information
    footer_text = fig.text(0.5, 0.05, 'Text Summarization Technology Applications - 2023', 
                          fontsize=10, ha='center', color='#7f8c8d')
    
    # Save the infographic
    plt.savefig('summarization_applications_infographic.png', dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.savefig('summarization_applications_infographic.svg', format='svg', bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    
    print("Infographic created: summarization_applications_infographic.png and .svg")

if __name__ == "__main__":
    # Ensure we're in the right directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Create the infographic
    create_summarization_applications_infographic()