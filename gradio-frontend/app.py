import gradio as gr

def greet(name):
    return f"Hello {name}, the Gradio Frontend is running!"

app = gr.Interface(fn=greet, inputs="text", outputs="text")

if __name__ == "__main__":
    app.launch(server_name="0.0.0.0", server_port=7860)
