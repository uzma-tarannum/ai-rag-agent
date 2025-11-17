import gradio as gr
import requests
 
API = "http://localhost:8000"
 
def ask(q):
    res = requests.post(f"{API}/query/", json={"question": q}).json()
    return res["answer"]
 
with gr.Blocks() as demo:
    gr.Markdown("# AI RAG + Agent Demo")
    q = gr.Textbox(label="Ask something")
    a = gr.Textbox(label="Answer")
    q.submit(ask, inputs=q, outputs=a)
 
demo.launch()