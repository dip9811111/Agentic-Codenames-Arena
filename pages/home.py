import gradio as gr
from support.game_settings import APP_DESCRIPTION_HTML, GAME_RULES_HTML

with gr.Blocks(fill_width=True) as demo:
    # Rules section with HTML
    with gr.Row(elem_id="row_description", equal_height=True):
        gr.HTML(APP_DESCRIPTION_HTML, elem_id="app_description")
        gr.HTML(GAME_RULES_HTML, elem_id="rules_accordion")

if __name__ == "__main__":
    demo.launch()
