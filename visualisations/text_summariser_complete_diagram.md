# Text Summariser Complete Semantic Diagram

```mermaid
graph TD
    %% Main System Components
    User[User] -->|Interacts with| WebInterface[Web Interface]
    WebInterface -->|Sends input to| TS[Text Summariser System]
    TS --> InputProcessing
    TS --> CoreFunctions
    TS --> AnalysisFeatures
    TS --> EvaluationMetrics
    TS --> OutputHandling
    
    %% Web Interface Section
    subgraph WebInterface[Web Interface - app.py]
        WebForm[Web Form] -->|Submits| RouteHandler[Route Handler]
        RouteHandler -->|Processes| InputType[Input Type Detection]
        InputType -->|Directs to| InputHandler[Input Handler]
        InputHandler -->|Calls| TSFunctions[Text Summariser Functions]
        TSFunctions -->|Returns| ResultPage[Result Page]
        ResultPage -->|Displays| DownloadOptions[Download Options]
    end
    
    %% Input Processing Section
    subgraph InputProcessing[Input Processing]
        TextInput[Text Input] --> PreprocessText[preprocess_text()]
        PDFInput[PDF Input] --> ReadPDF[read_pdf()]
        ImageInput[Image Input] --> ExtractTextFromImage[extract_text_from_image()]
        AudioInput[Audio Input] --> TranscribeAudio[transcribe_audio()]
        VideoInput[Video Input] --> SummarizeVideo[summarize_video()]
        
        %% Language Detection & Translation
        PreprocessText --> LangDetect[Language Detection]
        LangDetect -->|Non-English| Translate[Translation to English]
        LangDetect -->|English| NormText[Normalized Text]
    end
    
    %% Core Functions Section
    subgraph CoreFunctions[Core Functions]
        NormText --> ChunkText[chunk_text()]
        ReadPDF --> |Extracted Text| ChunkText
        ExtractTextFromImage --> |Extracted Text| ChunkText
        TranscribeAudio --> |Transcribed Text| ChunkText
        SummarizeVideo --> |Video Description| ChunkText
        Translate --> |Translated Text| ChunkText
        
        ChunkText --> SummarizeText[summarize_text()]
        
        %% Models used for summarization
        SummarizeText --> |Uses| Models
        subgraph Models[Summarization Models]
            T5Small[T5-Small]
            BartLarge[BART-Large-CNN]
            DistilBART[DistilBART]
            Pegasus[Pegasus-XSum]
            T53B[T5-3B]
        end
        
        %% Question Answering
        ChunkText --> AnswerQuestion[answer_question()]
    end
    
    %% Analysis Features Section
    subgraph AnalysisFeatures[Analysis Features]
        ProcessedText[Processed Text] --> ExtractKeywords[extract_keywords()]
        ProcessedText --> ExtractEntities[extract_entities()]
        ProcessedText --> AnalyzeSentiment[analyze_sentiment()]
        ProcessedText --> DetectBias[detect_bias()]
        ProcessedText --> ClassifyTopic[classify_topic()]
        ProcessedText --> ReadabilityScore[readability_score()]
    end
    
    %% Evaluation Metrics Section
    subgraph EvaluationMetrics[Evaluation Metrics]
        OriginalText[Original Text] --> |Compare with| SummaryText[Summary Text]
        SummaryText --> CompressionRatio[compression_ratio()]
        OriginalText & SummaryText --> EvaluateROUGE[evaluate_rouge_scores()]
        OriginalText & SummaryText --> EvaluateSimilarity[evaluate_similarity()]
        OriginalText & SummaryText --> EvaluateSummary[evaluate_summary()]
    end
    
    %% Output Handling Section
    subgraph OutputHandling[Output Handling]
        SummarizeText --> |Generates| FinalSummary[Final Summary]
        FinalSummary --> SaveAsTxt[save_as_txt()]
        FinalSummary --> SaveAsJson[save_as_json()]
        FinalSummary --> SaveAsPdf[save_as_pdf()]
        FinalSummary --> SaveAsDocx[save_as_docx()]
        
        SaveAsTxt --> |Creates| TextFile[Text File]
        SaveAsJson --> |Creates| JSONFile[JSON File]
        SaveAsPdf --> |Creates| PDFFile[PDF File]
        SaveAsDocx --> |Creates| DocxFile[DOCX File]
        
        TextFile & JSONFile & PDFFile & DocxFile --> ResultsFolder[Results Folder]
    end
    
    %% Visualization Section
    subgraph Visualization[Visualization]
        ResultsFolder --> VisScripts[Visualization Scripts]
        VisScripts --> WordCountDist[Word Count Distribution]
        VisScripts --> WordFreq[Word Frequency]
        VisScripts --> CompressionByType[Compression by Input Type]
        VisScripts --> SummaryLengthDist[Summary Length Distribution]
    end
    
    %% Data Flow Connections
    InputProcessing --> |Processed Input| CoreFunctions
    CoreFunctions --> |Generated Summary| AnalysisFeatures
    CoreFunctions --> |Original & Summary| EvaluationMetrics
    CoreFunctions --> |Final Summary| OutputHandling
    OutputHandling --> |Results| Visualization
    OutputHandling --> |Results| WebInterface
    
    %% External Dependencies
    ExternalDeps[External Dependencies] --> |Used by| TS
    subgraph ExternalDeps[External Dependencies]
        NLP[NLP Libraries]
        ML[ML Models]
        FileHandling[File Handling]
        MediaProcessing[Media Processing]
    end
    
    %% Legend
    classDef function fill:#f9f,stroke:#333,stroke-width:1px;
    classDef input fill:#bbf,stroke:#333,stroke-width:1px;
    classDef output fill:#bfb,stroke:#333,stroke-width:1px;
    classDef model fill:#fbb,stroke:#333,stroke-width:1px;
    classDef web fill:#fcf,stroke:#333,stroke-width:1px;
    
    class PreprocessText,ChunkText,SummarizeText,ReadPDF,ExtractTextFromImage,TranscribeAudio,SummarizeVideo,ExtractKeywords,ExtractEntities,AnalyzeSentiment,DetectBias,ClassifyTopic,ReadabilityScore,CompressionRatio,EvaluateROUGE,EvaluateSimilarity,EvaluateSummary,SaveAsTxt,SaveAsJson,SaveAsPdf,SaveAsDocx,AnswerQuestion function;
    class TextInput,PDFInput,ImageInput,AudioInput,VideoInput,OriginalText input;
    class FinalSummary,SummaryText,TextFile,JSONFile,PDFFile,DocxFile,ResultsFolder output;
    class T5Small,BartLarge,DistilBART,Pegasus,T53B model;
    class WebForm,RouteHandler,InputType,InputHandler,TSFunctions,ResultPage,DownloadOptions web;
```

## Diagram Description

This comprehensive semantic diagram illustrates the complete architecture and data flow of the text summarization system. The system integrates a web interface (app.py) with the core text summarization engine (text_summariser.py) and includes visualization capabilities.

### Main Components:

1. **Web Interface (app.py)**:
   - Provides a user-friendly interface for submitting content for summarization
   - Handles different input types (text, PDF, image, audio, video)
   - Processes submissions through appropriate routes
   - Displays results and offers download options in various formats

2. **Input Processing**:
   - Handles various input types through specialized functions
   - Includes language detection and translation for non-English content
   - Normalizes and prepares text for summarization

3. **Core Functions**:
   - Implements text chunking for handling large documents
   - Provides the main summarization functionality using transformer-based models
   - Includes question answering capabilities for interactive use
   - Supports multiple summarization models (T5, BART, DistilBART, Pegasus)

4. **Analysis Features**:
   - Extracts additional insights from text including keywords, entities, sentiment
   - Detects bias, classifies topics, and evaluates readability
   - Enhances the summary with contextual information

5. **Evaluation Metrics**:
   - Assesses summary quality through various metrics
   - Calculates compression ratio, ROUGE scores, and semantic similarity
   - Provides comprehensive evaluation of summary effectiveness

6. **Output Handling**:
   - Saves summaries in multiple formats (TXT, JSON, PDF, DOCX)
   - Organizes results in a structured folder system
   - Makes results available for download and further analysis

7. **Visualization**:
   - Generates visual representations of summarization results
   - Includes word count distribution, word frequency analysis
   - Shows compression by input type and summary length distribution

The diagram shows how data flows from user input through the web interface, to processing by the summarization engine, and finally to output handling and visualization. External dependencies such as NLP libraries, ML models, file handling utilities, and media processing tools support the entire system.

### Color Coding:
- Purple: Functions
- Blue: Input data
- Green: Output data
- Red: Models
- Pink: Web interface components

Arrows indicate the flow of data between components, showing the complete lifecycle from input through processing to final output and evaluation.