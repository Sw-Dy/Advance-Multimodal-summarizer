# Text Summarization System Workflow Diagram

```mermaid
graph TD
    %% Main Components
    subgraph "text_summariser.py"
        TS[Text Summarizer Module] --> |Processes| InputHandling
        
        subgraph "Input Processing"
            InputHandling[Input Handling] --> TextPrep[Text Preprocessing]
            InputHandling --> PDFProc[PDF Processing]
            InputHandling --> ImgProc[Image Processing]
            InputHandling --> AudioProc[Audio Processing]
            InputHandling --> VideoProc[Video Processing]
        end
        
        subgraph "Core Functions"
            TextPrep --> Summarize[Summarize Text]
            PDFProc --> Summarize
            ImgProc --> Summarize
            AudioProc --> Summarize
            VideoProc --> Summarize
            
            Summarize --> |Uses| Models["Models (T5, BART, DistilBART, Pegasus)"]
            Summarize --> |Chunks text| ChunkText[Chunk Text]
        end
        
        subgraph "Analysis Features"
            Summarize --> Keywords[Extract Keywords]
            Summarize --> Entities[Extract Entities]
            Summarize --> Sentiment[Analyze Sentiment]
            Summarize --> Topic[Classify Topic]
            Summarize --> Readability[Readability Score]
            Summarize --> QA[Question Answering]
        end
        
        subgraph "Output Formats"
            Summarize --> SaveTXT[Save as TXT]
            Summarize --> SaveJSON[Save as JSON]
            Summarize --> SavePDF[Save as PDF]
            Summarize --> SaveDOCX[Save as DOCX]
        end
    end
    
    subgraph "app.py"
        App[Flask Web Application] --> |Routes| Routes
        
        subgraph "Web Routes"
            Routes --> IndexRoute[Index Route]
            Routes --> SummarizeRoute[Summarize Route]
            Routes --> DownloadRoute[Download Route]
            Routes --> QuestionRoute[Ask Question Route]
        end
        
        subgraph "User Interaction"
            IndexRoute --> |Renders| UI[Web Interface]
            UI --> |Submits| SummarizeRoute
            SummarizeRoute --> |Calls| TS
            SummarizeRoute --> |Stores| SessionData[Session Data]
            SessionData --> DownloadRoute
            SessionData --> QuestionRoute
        end
    end
    
    subgraph "check_score.py"
        CS[Evaluation Module]
        
        subgraph "Input"
            OriginalPDF[Original PDF] --> CS
            SummaryPDF[Summary PDF] --> CS
        end
        
        subgraph "Evaluation Metrics"
            CS --> Rouge[ROUGE Scores]
            CS --> BERTScore[BERTScore]
            CS --> METEOR[METEOR Score]
            CS --> Perplexity[Perplexity Score]
            CS --> CosineSim[Cosine Similarity]
            CS --> SimMatrix[Similarity Matrix]
        end
    end
    
    %% Cross-component relationships
    App --> |Uses| TS
    CS --> |Evaluates output from| TS
    
    %% Data flow
    User([User]) --> |Inputs| App
    App --> |Returns| Results([Results])
    Results --> |Can be evaluated by| CS
    CS --> |Provides metrics to| User
```

## Diagram Description

This Mermaid diagram illustrates the workflow and semantic relationships in the text summarization project, showing how the three main components interact:

1. **text_summariser.py**: The core module that handles various input types (text, PDF, image, audio, video), processes them through appropriate pipelines, applies summarization models, and provides additional analysis features.

2. **app.py**: The Flask web application that provides a user interface for interacting with the summarization system, handling user inputs, routing requests to the appropriate functions, and returning results.

3. **check_score.py**: The evaluation module that assesses the quality of summaries using various metrics like ROUGE, BERTScore, METEOR, and others.

The diagram shows the data flow from user input through the web interface, to processing by the summarization module, and finally to evaluation of the results.