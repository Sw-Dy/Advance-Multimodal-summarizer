import os
import uuid
import logging
import warnings
import torch
from flask import Flask, render_template, request, redirect, url_for, jsonify, send_file
from werkzeug.utils import secure_filename
from text_summariser import (
    summarize_text, preprocess_text, extract_keywords, extract_entities,
    analyze_sentiment, classify_topic, readability_score, read_pdf,
    extract_text_from_image, transcribe_audio, summarize_video, answer_question,
    save_as_txt, save_as_json, save_as_pdf, save_as_docx
)
from langdetect import detect
from deep_translator import GoogleTranslator
from nltk.tokenize import sent_tokenize, word_tokenize
import textstat

# Configure environment for better performance and clearer messages
os.environ["USE_TF"] = "0"  # Use PyTorch instead of TensorFlow

# Log device information instead of suppressing it
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# Configure TensorFlow to use OneDNN optimizations appropriately
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "1"  # Enable optimizations for better performance

# Suppress Hugging Face warnings
warnings.filterwarnings("ignore", category=UserWarning, module="transformers")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Configure folders
UPLOAD_FOLDER = 'uploads'
RESULTS_FOLDER = 'results'

for folder in [UPLOAD_FOLDER, RESULTS_FOLDER]:
    if not os.path.exists(folder):
        os.makedirs(folder)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Store session data
session_data = {}

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    """Process and summarize text from various input sources"""
    try:
        # Generate a unique session ID
        session_id = str(uuid.uuid4())
        
        # Get model choice and max words
        model_choice = request.form.get('model_choice', 'bart-large')
        max_words = int(request.form.get('max_words', 150))
        
        # Process input based on type
        user_input, input_type = process_input()
        
        if not user_input or not user_input.strip():
            return render_template('index.html', error="Please provide valid input")
        
        # Detect language and translate if needed
        user_input = translate_if_needed(user_input)
        
        # Process and summarize text
        processed_text = preprocess_text(user_input)
        # Pass optimize_for_rouge=True to improve summary quality
        summary = summarize_text(processed_text, model_choice, max_words, optimize_for_rouge=True)
        
        # Perform additional analysis
        analysis_result = perform_analysis(user_input)
        
        # Prepare result data
        result = {
            "summary": summary,
            "original_text": user_input,
            "analysis": analysis_result
        }
        
        # Save results for later retrieval
        session_data[session_id] = {
            "result": result,
            "model_choice": model_choice,
            "input_type": input_type
        }
        
        # Save summary in different formats
        save_results(summary, result, session_id)
        
        return render_template('result.html', result=result, session_id=session_id)
    
    except Exception as e:
        logger.error(f"Error in /summarize route: {str(e)}", exc_info=True)
        return render_template('index.html', error=f"An error occurred: {str(e)}")

def process_input():
    """Process different types of input and return the text content"""
    if request.form.get('text_input'):
        return request.form.get('text_input'), "text"
    
    elif 'file_input' in request.files and request.files['file_input'].filename:
        return process_text_file(), "file"
    
    elif 'pdf_input' in request.files and request.files['pdf_input'].filename:
        return process_pdf_file(), "pdf"
    
    elif 'image_input' in request.files and request.files['image_input'].filename:
        return process_image_file(), "image"
    
    elif 'audio_input' in request.files and request.files['audio_input'].filename:
        return process_audio_file(), "audio"
    
    elif 'video_input' in request.files and request.files['video_input'].filename:
        return process_video_file(), "video"
    
    else:
        return "", ""

def process_text_file():
    """Process uploaded text file"""
    file = request.files['file_input']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        # Try with different encoding if utf-8 fails
        with open(filepath, 'r', encoding='latin-1') as f:
            return f.read()

def process_pdf_file():
    """Process uploaded PDF file"""
    file = request.files['pdf_input']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return read_pdf(filepath)

def process_image_file():
    """Process uploaded image file"""
    file = request.files['image_input']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return extract_text_from_image(filepath)

def process_audio_file():
    """Process uploaded audio file"""
    file = request.files['audio_input']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return transcribe_audio(filepath)

def process_video_file():
    """Process uploaded video file"""
    file = request.files['video_input']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return summarize_video(filepath)

def translate_if_needed(text):
    """Detect language and translate to English if needed"""
    try:
        language = detect(text)
        if language != "en":
            return GoogleTranslator(source=language, target="en").translate(text)
        return text
    except Exception as e:
        logger.warning(f"Language detection failed: {str(e)}")
        return text  # Return original text if translation fails

def perform_analysis(text):
    """Perform various text analysis functions"""
    try:
        # Calculate readability metrics
        readability_value = readability_score(text)
        # Calculate average sentence length
        sentences = sent_tokenize(text)
        words = word_tokenize(text)
        avg_sentence_length = round(len(words) / len(sentences), 1) if sentences else 0
        
        # Calculate complex word percentage (words with 3+ syllables)
        complex_words = sum(1 for word in words if textstat.syllable_count(word) >= 3)
        complex_word_percent = round((complex_words / len(words)) * 100, 1) if words else 0
        
        # Get readability level description
        readability_level = "Easy to read"
        if readability_value < 50:
            readability_level = "Difficult to read"
        elif readability_value < 70:
            readability_level = "Moderately difficult"
        
        # Extract keywords with error handling
        try:
            keywords = extract_keywords(text)[:10]
        except Exception as e:
            logger.error(f"Error extracting keywords: {str(e)}")
            keywords = []
            
        # Extract entities with error handling
        try:
            entities = extract_entities(text)[:15]
        except Exception as e:
            logger.error(f"Error extracting entities: {str(e)}")
            entities = []
            
        # Analyze sentiment with error handling
        try:
            sentiment = analyze_sentiment(text)
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {str(e)}")
            sentiment = 0
            
        # Classify topic with error handling
        try:
            topic = classify_topic(text)
        except Exception as e:
            logger.error(f"Error classifying topic: {str(e)}")
            topic = {
                "primary": "Unknown",
                "confidence": 0,
                "secondary": [],
                "secondary_scores": []
            }
        
        return {
            "keywords": keywords,
            "entities": entities,
            "sentiment": sentiment,
            "topic": topic,
            "readability": {
                "score": readability_value,
                "level": readability_level,
                "avg_sentence_length": avg_sentence_length,
                "complex_word_percent": complex_word_percent
            }
        }
    except Exception as e:
        logger.error(f"Error in text analysis: {str(e)}", exc_info=True)
        return {
            "keywords": [],
            "entities": [],
            "sentiment": 0,
            "topic": {
                "primary": "Unknown",
                "confidence": 0,
                "secondary": [],
                "secondary_scores": []
            },
            "readability": {
                "score": "N/A",
                "level": "Unknown",
                "avg_sentence_length": 0,
                "complex_word_percent": 0
            }
        }

def save_results(summary, result, session_id):
    """Save results in different formats"""
    result_dir = os.path.join(RESULTS_FOLDER, session_id)
    if not os.path.exists(result_dir):
        os.makedirs(result_dir)
    
    try:
        save_as_txt(summary, os.path.join(result_dir, "summary.txt"))
        save_as_json(result, os.path.join(result_dir, "summary.json"))
        save_as_pdf(summary, os.path.join(result_dir, "summary.pdf"))
        save_as_docx(summary, os.path.join(result_dir, "summary.docx"))
    except Exception as e:
        logger.error(f"Error saving results: {str(e)}", exc_info=True)

@app.route('/download/<session_id>/<format>')
def download(session_id, format):
    """Download summary in different formats"""
    if session_id not in session_data:
        return redirect(url_for('index'))
    
    result_dir = os.path.join(RESULTS_FOLDER, session_id)
    
    if format == 'txt':
        return send_file(os.path.join(result_dir, "summary.txt"), as_attachment=True)
    elif format == 'json':
        return send_file(os.path.join(result_dir, "summary.json"), as_attachment=True)
    elif format == 'pdf':
        return send_file(os.path.join(result_dir, "summary.pdf"), as_attachment=True)
    elif format == 'docx':
        return send_file(os.path.join(result_dir, "summary.docx"), as_attachment=True)
    else:
        return redirect(url_for('index'))

@app.route('/ask_question/<session_id>', methods=['POST'])
def ask_question(session_id):
    """Answer questions about the original text"""
    if session_id not in session_data:
        return render_template('index.html', error="Session expired or invalid")
    
    question = request.form.get('question')
    if not question:
        return render_template('result.html', result=session_data[session_id]['result'], session_id=session_id, error="No question provided")
    
    try:
        original_text = session_data[session_id]['result']['original_text']
        answer = answer_question(original_text, question)
        # Render the result template with the question and answer
        return render_template('result.html', 
                              result=session_data[session_id]['result'], 
                              session_id=session_id, 
                              question=question, 
                              answer=answer)
    except Exception as e:
        logger.error(f"Error in question answering: {str(e)}", exc_info=True)
        return render_template('result.html', 
                              result=session_data[session_id]['result'], 
                              session_id=session_id, 
                              error=f"Failed to answer question: {str(e)}")

@app.route('/api/ask_question/<session_id>', methods=['POST'])
def api_ask_question(session_id):
    """API endpoint to answer questions about the original text"""
    if session_id not in session_data:
        return jsonify({"error": "Session expired or invalid"}), 400
    
    data = request.get_json()
    question = data.get('question') if data else None
    
    if not question:
        return jsonify({"error": "No question provided"}), 400
    
    try:
        original_text = session_data[session_id]['result']['original_text']
        answer = answer_question(original_text, question)
        return jsonify({
            "question": question,
            "answer": answer,
            "success": True
        })
    except Exception as e:
        logger.error(f"Error in API question answering: {str(e)}", exc_info=True)
        return jsonify({"error": f"Failed to answer question: {str(e)}", "success": False}), 500

@app.route('/api/summarize', methods=['POST'])
def api_summarize():
    """API endpoint for summarization"""
    try:
        data = request.json
        if not data or 'text' not in data:
            return jsonify({"error": "No text provided"}), 400
            
        text = data['text']
        model_choice = data.get('model', 'bart-large')
        max_words = int(data.get('max_words', 150))
        
        # Process text
        processed_text = preprocess_text(text)
        summary = summarize_text(processed_text, model_choice, max_words)
        
        # Perform analysis if requested
        analysis = None
        if data.get('include_analysis', False):
            analysis = perform_analysis(text)
        
        response = {"summary": summary}
        if analysis:
            response["analysis"] = analysis
            
        return jsonify(response)
    
    except Exception as e:
        logger.error(f"API error: {str(e)}", exc_info=True)
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)