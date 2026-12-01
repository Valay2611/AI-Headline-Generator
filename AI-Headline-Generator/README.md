# AI Headline & Title Generator

## Project Overview

An AI-powered application that generates 10 catchy and meaningful headlines from an article or topic using Google's Gemini API.

Each generated headline receives a clarity score between 1 and 10. The results are sorted and displayed in a table.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- JSON
- Pandas
- Prompt Engineering

## Features

- Article and topic input
- Generates 10 unique headlines
- AI-based clarity scoring
- Sorted headline results
- JSON and CSV downloads

## Installation

1. Clone the repository.

2. Install dependencies:

   pip install -r requirements.txt

3. Create a .env file and add:

   GEMINI_API_KEY=your_api_key
   GEMINI_MODEL=gemini-2.5-flash

4. Run the application:

   streamlit run app.py

## Project Objective

To demonstrate how Generative AI and prompt engineering can assist writers and content creators in generating clear, engaging and relevant headlines.
