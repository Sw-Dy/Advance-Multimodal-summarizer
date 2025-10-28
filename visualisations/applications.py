from PIL import Image, ImageDraw, ImageFont

# Create a blank white image
width, height = 1200, 800
image = Image.new('RGB', (width, height), 'white')
draw = ImageDraw.Draw(image)

# Load fonts
try:
    title_font = ImageFont.truetype("arial.ttf", 40)
    subtitle_font = ImageFont.truetype("arial.ttf", 24)
    text_font = ImageFont.truetype("arial.ttf", 20)
except IOError:
    title_font = subtitle_font = text_font = ImageFont.load_default()

# Draw title
draw.text((width // 2 - 300, 30), "Text Summarization Applications", fill="black", font=title_font)

# Application data (without emojis)
applications = [
    ("AI-powered News Summarization", "Converts news to summaries."),
    ("Academic Research Summarization", "Helps with research papers."),
    ("AI-based Transcription Services", "Converts lectures to text."),
    ("Legal & Financial Doc Processing", "Summarizes contracts & reports."),
    ("Multilingual Translation & Summarization", "Supports multiple languages."),
]

# Define card layout
card_width = 350
card_height = 120
x_margin = 80
y_margin = 120
x_spacing = 40
y_spacing = 40

# Card positions
positions = [
    (x_margin, y_margin),
    (x_margin + card_width + x_spacing, y_margin),
    (x_margin + 2 * (card_width + x_spacing), y_margin),
    (x_margin + 75, y_margin + card_height + y_spacing + 30),
    (x_margin + card_width + x_spacing + 75, y_margin + card_height + y_spacing + 30),
]

# Draw application cards
for (title, desc), (x, y) in zip(applications, positions):
    draw.rectangle([x, y, x + card_width, y + card_height], outline="black", width=2)
    draw.text((x + 10, y + 10), title, fill="black", font=subtitle_font)
    draw.text((x + 10, y + 50), desc, fill="gray", font=text_font)

# Draw center note
center_note = "AI is at the core of all these applications."
draw.text((width // 2 - 220, height - 80), center_note, fill="black", font=text_font)

# Save image
output_path = "/mnt/data/text_summarization_slide_clean.png"
image.save(output_path)

output_path
