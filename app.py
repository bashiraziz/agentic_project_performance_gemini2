import gradio as gr
import pandas as pd
from executor import AgentExecutor
from dotenv import load_dotenv
import os
import ast

load_dotenv()
executor = AgentExecutor()

df_global = None

def handle_upload(file):
    global df_global
    if file is None:
        return "Please upload a CSV file.", None
    try:
        df_global = pd.read_csv(file.name)
        return "✅ File uploaded successfully!", df_global.head()
    except Exception as e:
        return f"❌ Failed to load file: {e}", None

def ask_agent(question):
    global df_global
    if df_global is None:
        return "⚠️ Please upload a CSV file first."
    return executor.run(question, df_global)

def clear_question_and_response():
    return "", ""

def reset_all():
    global df_global
    df_global = None
    return "", None, "", "", gr.Radio(choices=[], value=None), None

def suggest_questions():
    global df_global
    if df_global is None:
        # No data uploaded yet, clear suggestions
        return gr.Radio(choices=[], value=None)
    from openai import OpenAI
    load_dotenv()
    client = OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta"
    )
    prompt = f"""Given the following project dataset, suggest 5 concise and as unique as possible natural language questions a business user might ask (no repeats from previous suggestions). 
Only return a Python list of the 5 questions, no explanation, no code block or triple backticks.
{df_global.head(10).to_markdown(index=False)}
Example format: ["Which projects are delayed?", "List projects over budget", ...]
"""
    try:
        response = client.chat.completions.create(
            model="gemini-2.0-flash",
            messages=[{"role": "user", "content": prompt}]
        )
        output = response.choices[0].message.content.strip()
        # --- Remove code fencing and parse as list ---
        if output.startswith("```"):
            output = output.strip("` \n")
            lines = output.splitlines()
            if lines and lines[0].strip().startswith("python"):
                lines = lines[1:]
            output = "\n".join(lines)
        try:
            questions = ast.literal_eval(output)
            if not isinstance(questions, list):
                raise ValueError
        except Exception:
            questions = [line.strip("-* ") for line in output.splitlines() if line.strip()]
        # Final check: only keep nonempty string questions
        questions = [q for q in questions if isinstance(q, str) and q.strip()]
        return gr.Radio(choices=questions[:5], value=None)  # <--- THE CRUCIAL LINE
    except Exception as e:
        return gr.Radio(choices=[f"❌ Gemini API error: {e}"], value=None)

with gr.Blocks(theme=gr.themes.Default(primary_hue="violet")) as demo:
    gr.Markdown(
        "<h1 style='display:flex;align-items:center;gap:8px;'>"
        "📊 Project Performance Analyzer using Gemini 2.0 Flash"
        "</h1>"
        "<p><a href='https://huggingface.co/spaces/bashiraziz/Project-Performance-Agent/blob/main/project_performance_sample_file.csv' target='_blank'>"
        "📥 Download Sample CSV File</a></p>"
    )
    with gr.Row():
        reset_btn = gr.Button("🔁 Reset App", elem_id="reset-btn")
        file_input = gr.File(label="Upload CSV File", file_types=[".csv"])
        upload_status = gr.Textbox(label="Upload Status", interactive=False)

    preview = gr.Dataframe(label="CSV Preview")

    with gr.Row():
        question_input = gr.Textbox(label="Ask Gemini", placeholder="Which projects have CPI < 1?", scale=8)
        clear_btn = gr.Button("🧹 Clear Q&A", scale=2)
    ai_output = gr.Textbox(label="AI Response", lines=6)

    with gr.Column():
        suggest_btn = gr.Button("💡 Suggest Questions")
        suggested_qs = gr.Radio(
            label="💡 Suggested Questions (click to use)",
            choices=[],
            interactive=True
        )

    file_input.change(fn=handle_upload, inputs=[file_input], outputs=[upload_status, preview])
    question_input.submit(fn=ask_agent, inputs=[question_input], outputs=[ai_output])
    clear_btn.click(fn=clear_question_and_response, inputs=[], outputs=[question_input, ai_output])
    reset_btn.click(
        fn=reset_all,
        inputs=[],
        outputs=[upload_status, preview, question_input, ai_output, suggested_qs, file_input]
    )
    suggest_btn.click(fn=suggest_questions, outputs=[suggested_qs])
    suggested_qs.change(fn=lambda q: q, inputs=[suggested_qs], outputs=[question_input])
    send_button = gr.Button("🚀 Send")
    send_button.click(fn=ask_agent, inputs=[question_input], outputs=[ai_output])

if __name__ == "__main__":
    demo.launch()