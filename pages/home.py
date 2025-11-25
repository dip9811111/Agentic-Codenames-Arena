import gradio as gr
from support.game_settings import APP_DESCRIPTION, GAME_RULES_HTML

with gr.Blocks(fill_width=True) as demo:
    # Rules section with HTML
    with gr.Row(elem_id="row_description", equal_height=True):
        gr.Markdown(APP_DESCRIPTION, elem_id="app_description")
        gr.HTML(GAME_RULES_HTML, elem_id="rules_accordion")

    # with gr.Row():
    #     gr.HTML("""
    #         <div style="text-align: center; margin: 2rem 0;">
    #             <p style="font-size: 1.2rem;">Ready to start playing?</p>
    #             <p style="color: #666;">Navigate to the <strong>Play</strong> page to begin your game!</p>
    #         </div>
    #     """)

if __name__ == "__main__":
    demo.launch()
