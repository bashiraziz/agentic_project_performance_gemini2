# 🤖 Agentic Project Performance App (Gemini 2.0 Flash)

A modular, agentic AI app for project data analysis powered by Google Gemini 2.0 Flash LLM and a multi-tool agent structure.

---

## 🚀 Local Installation & Usage

1. **Clone/Download the repo and unzip:**
    ```bash
    unzip agentic_project_performance_gemini2.zip
    cd agentic_project_performance_gemini2
    ```

2. **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # On Windows:
    venv\Scripts\activate
    # On Mac/Linux:
    source venv/bin/activate
    ```

3. **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```

4. **Set your Gemini API key:**
    - Copy `.env.example` to `.env` and paste your API key:
      ```
      GEMINI_API_KEY=your-actual-gemini-key-here
      ```

5. **Run the app:**
    ```bash
    python app.py
    ```
    The Gradio UI will open in your browser.

---

## 📥 Sample Data

- Find a 30-project sample CSV in `/sample_data/sample_project_data.csv`.
- Upload it and ask questions like:
    - `Which projects are delayed?`
    - `Show actual and remaining days for each project.`
    - `Which projects are over budget?`

---

## ☁️ Deploying on Hugging Face Spaces

1. **Create a new Space (select Gradio as SDK).**
2. **Push your code to the repo (can use Git or web upload):**
    - Ensure your `requirements.txt` and `app.py` are in the root.
3. **Set your secret Gemini key in the HF Space settings:**
    - Go to your Space → Settings → Secrets
    - Add:
      ```
      GEMINI_API_KEY=your-actual-gemini-key-here
      ```
4. **(Optional) Add a `README.md` to your repo for others to view instructions.**

---

## 🧩 File Structure

- `app.py`: Gradio UI app entry point
- `agents/`: Contains the project agent
- `tools/`: Tools for question answering and schedule analysis
- `executor.py`: Manages tool selection and agent execution
- `requirements.txt`: All Python dependencies
- `.env.example`: Sample env for your API key
- `sample_data/`: Sample CSV files

---

## 💬 Extending

- Add more agents in `agents/`
- Add new tools (e.g. SPI/CPI) in `tools/`
- Plug them into the agent or create new agent roles

---

Made with 💡 and Gemini 2.0 Flash!
