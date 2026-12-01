# AI Headline & Title Generator

An AI-powered application that generates 10 creative, relevant and engaging headlines from an article or topic using Google's Gemini API. Each headline is evaluated based on clarity and ranked automatically.

## Project Overview

Writers, bloggers and content creators often struggle to create clear and catchy headlines. This project uses Generative AI to simplify the process by generating multiple headline suggestions and evaluating their clarity.

Users can paste an article or enter a topic. The application sends the input to Google's Gemini model and receives 10 headlines in structured JSON format, each with a clarity score between 1 and 10.

## Objectives

- Generate 10 relevant headline suggestions.
- Use Generative AI for automated headline creation.
- Evaluate headlines using clarity scores.
- Rank headlines from highest to lowest clarity.
- Provide downloadable results in JSON and CSV formats.

## Features

- Article-based headline generation.
- Topic-based headline generation.
- Gemini API integration.
- Prompt engineering.
- Structured JSON responses.
- Clarity scoring from 1 to 10.
- Automatic ranking and sorting.
- Average and highest clarity statistics.
- JSON and CSV downloads.
- Interactive Streamlit interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| Google Gemini API | Headline generation |
| Google Gen AI SDK | Gemini API integration |
| Prompt Engineering | Guide AI-generated responses |
| JSON | Structured AI output |
| Pandas | Data processing and CSV export |
| python-dotenv | Environment variable management |

## System Workflow

1. User selects Article or Topic input.
2. User enters the article or topic.
3. Python sends the input and system prompt to Gemini.
4. Gemini generates 10 headline suggestions.
5. Gemini returns structured JSON containing headlines and clarity scores.
6. Python validates the response and checks the scores.
7. Headlines are sorted in descending order of clarity.
8. Streamlit displays the results and summary statistics.
9. Users can download the results as JSON or CSV.

## Project Structure

```text
AI-Headline-Generator/
|
|-- app.py
|-- generator.py
|-- prompt.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
|
|-- assets/
    |-- screenshots/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Valay2611/AI-Headline-Generator.git
cd AI-Headline-Generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_supported_gemini_model
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open at:

```text
http://localhost:8501
```

## Output

The application displays:

- 10 generated headlines.
- Individual clarity scores.
- Ranked headline suggestions.
- Total number of headlines.
- Average clarity score.
- Highest clarity score.

Users can download the generated results in JSON and CSV formats.

## Clarity Scoring

Each headline receives an AI-generated clarity score from 1 to 10.

| Score | Interpretation |
|---|---|
| 1–3 | Difficult to understand |
| 4–6 | Moderately clear |
| 7–8 | Clear and understandable |
| 9–10 | Extremely clear and precise |

The scores are AI-generated evaluations and should be treated as suggestions rather than objective measurements.

## Future Improvements

- Add multiple headline writing styles.
- Include SEO keyword optimization.
- Add tone selection such as professional, creative and informative.
- Allow users to compare different headline variations.
- Introduce readability and engagement analysis.

## Author

**Valay Mhatre**

GitHub: [Valay2611](https://github.com/Valay2611)

## License

This project is developed for educational and academic purposes.