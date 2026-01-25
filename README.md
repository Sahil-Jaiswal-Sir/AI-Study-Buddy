# AI Study Buddy (Streamlit)

AI Study Buddy is a **Streamlit** web app that lets you interact with an LLM-powered study assistant in your browser. It separates the language model logic from the app UI for easier tweaking and experimentation.

## Features

- Web-based interface built with Streamlit for quick, interactive use.
- `llm_client.py` encapsulates all LLM calls and prompt logic.  
- `app.py` runs the Streamlit frontend and wires user input to the LLM client.
- Dependencies managed via `requirements.txt` for easy setup and sharing.

## Project Structure

```bash
.
├── app.py          # Streamlit app entry point
├── llm_client.py   # LLM client / model wrapper
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9+  
- A supported LLM API key (for example OpenAI, Groq, etc.), stored as an environment variable (for example `OPENAI_API_KEY`).  
- The packages listed in `requirements.txt`.

_Update the API provider name and environment variable to match your implementation in `llm_client.py`._

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. (Optional but **recommended**) create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install dependencies from `requirements.txt`:

   ```bash
   pip install -r requirements.txt
   ```

4. Set your API key environment variable (example):

   ```bash
   # Windows (PowerShell)
   setx OPENAI_API_KEY "your_api_key_here"

   # macOS / Linux (bash/zsh)
   export OPENAI_API_KEY="your_api_key_here"
   ```

## Usage

From the project root, run:

```bash
streamlit run app.py
```

Then open the provided local URL in your browser if it does not open automatically.

Typical workflow:

- Enter your study topic or question in the sidebar or main input box.  
- Choose any available mode (for example explanation, quiz, summary) if your UI supports modes.  
- Read and iterate on the generated response until you understand the concept.  

## How it works

- `llm_client.py`: Handles model configuration, prompt building, and sending requests to the LLM API, and returns structured responses to the app.  
- `app.py`: Defines the Streamlit layout, collects user input, calls functions from `llm_client.py`, and displays responses in a clean interface.

You can swap models, change system prompts, or modify temperature and other parameters directly inside `llm_client.py`.

## Roadmap

- Add conversation history and session persistence.  
- Add topic-based quizzes with scoring and progress tracking.  
- Allow exporting notes or Q&A to markdown or PDF.  
- Deploy to Streamlit Community Cloud or another hosting platform.

_Edit or replace these items with your own plans._

## Contributing

Contributions and suggestions are welcome.

- Open an issue for bugs or feature ideas.  
- Fork the repo, create a branch, and open a pull request with a clear description.
