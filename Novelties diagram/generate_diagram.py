import os
import subprocess

def generate_diagram():
    """Generate SVG and PNG diagrams from the DOT file"""
    input_file = "summarization_pipeline_diagram.dot"
    output_svg = "summarization_pipeline_diagram.svg"
    output_png = "summarization_pipeline_diagram.png"
    
    # Check if the DOT file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        return False
    
    try:
        # Run the Graphviz dot command to generate SVG
        subprocess.run(
            ["dot", "-Tsvg", input_file, "-o", output_svg],
            check=True
        )
        print(f"Successfully generated {output_svg}")
        
        # Run the Graphviz dot command to generate PNG
        subprocess.run(
            ["dot", "-Tpng", "-Gdpi=300", input_file, "-o", output_png],
            check=True
        )
        print(f"Successfully generated {output_png}")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error generating diagram: {e}")
        return False
    except FileNotFoundError:
        print("Error: Graphviz 'dot' command not found. Please install Graphviz.")
        return False

if __name__ == "__main__":
    # Change to the directory containing this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Generate the diagram
    generate_diagram()