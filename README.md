# Excuse.AI 🤖

Excuse.AI is an AI-powered excuse generator built using Python, Streamlit, and Google's Gemini API.

It generates creative, funny, dramatic, and imaginative excuses based on a user's situation and preferred tone.

## ✨ Features

- Generate AI-powered excuses.
- Choose from different tones:
  - Funny
  - Dramatic
  - Sci-fi
- Simple and user-friendly interface.
- Powered by Google's Gemini API.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API

## 🚀 Installation and Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/jeslinmariyamraji-blip/Excuse-AI.git
   ```

2. Navigate to the project folder:

   ```bash
   cd Excuse-AI
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a file named `secrets.toml` inside a `.streamlit` folder.

5. Add your Gemini API key:

   ```toml
   GEMINI_API_KEY = "your_api_key_here"
   ```

6. Run the application:

   ```bash
   streamlit run app.py
   ```

## 🔐 API Key Security

This project uses a Gemini API key stored in Streamlit secrets.

Never upload your actual API key or `secrets.toml` file to GitHub.

## 👩‍💻 Author

Created as a Python and Generative AI project.
