"""
app.py

Chat app with Service 1 (API-backed gene lookup) wired in as a function-calling
tool. Follows the same 5-step flow from 05_1_tools.ipynb:
  1. Request to the model with tools it could call
  2. Receive a tool call from the model
  3. Execute code on our side using the tool call's arguments
  4. Send the tool's output back to the model
  5. Receive the model's final, natural-language response
"""

import json
import logging
import gradio as gr
from config import get_client, MODEL
from persona import SYSTEM_PROMPT
from services.gene_lookup import lookup_gene, GENE_LOOKUP_TOOL
from services.semantic_search import search_lab_papers, SEMANTIC_SEARCH_TOOL
from services.literature_search import search_recent_literature, SERVICE3_TOOL

# Silent by default -- flip level to logging.DEBUG to see tool-call traffic
# (which tool was called, with what args, and the full raw result) again
# without touching any code below.
logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

# Instantiate once at module load, not per-request -- avoids re-authenticating
# on every single chat turn.
client = get_client()

# All tools available to the model -- Services 1, 2, and 3.
TOOLS = [GENE_LOOKUP_TOOL, SEMANTIC_SEARCH_TOOL, SERVICE3_TOOL]

# Maps a tool's name (as the model will refer to it) to the actual Python
# function that executes it. This is how step 3 knows what to call.
TOOL_FUNCTIONS = {
    "lookup_gene": lookup_gene,
    "search_lab_papers": search_lab_papers,
    "search_recent_literature": search_recent_literature,
}


def _extract_text(content) -> str:
    """
    Gradio 6 sometimes represents a message's content as a plain string, and
    sometimes as a list of parts like [{"type": "text", "text": "..."}]
    (its internal multimodal format). The Responses API only understands its
    own part types (input_text/output_text/etc.), not Gradio's "text" label,
    so we normalize everything down to a plain string here.
    """
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(
            part.get("text", "") for part in content if isinstance(part, dict)
        )
    return str(content)


def respond(message: str, history: list[dict]) -> str:
    """
    Called by Gradio on every user turn. Rebuilds the conversation as a plain
    list of {role, content} messages, then runs the tool-calling loop below.
    """
    clean_history = [
        {"role": m["role"], "content": _extract_text(m["content"])} for m in history
    ]
    input_list = clean_history + [{"role": "user", "content": message}]

    # --- Step 1: request to the model with tools it could call ---
    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_PROMPT,
        tools=TOOLS,
        input=input_list,
    )

    # --- Step 2/3: check for tool calls and execute them locally ---
    # response.output is a list that may contain reasoning items, function
    # calls, and/or a final message -- we append the whole thing to input_list
    # so the model's own tool-call items are preserved in context.
    input_list += response.output

    made_a_tool_call = False
    for item in response.output:
        if item.type == "function_call" and item.name in TOOL_FUNCTIONS:
            made_a_tool_call = True
            logger.debug("Tool called: %s with args %s", item.name, item.arguments)
            args = json.loads(item.arguments)
            result = TOOL_FUNCTIONS[item.name](**args)
            logger.debug("Full tool result:\n%s\n", result)

            # --- Step 4: send the tool's output back to the model ---
            input_list.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(result),
            })

    # --- Step 5: get the final natural-language response ---
    # Only needed if a tool was actually called; otherwise response.output_text
    # from the first call is already the final answer.
    if made_a_tool_call:
        response = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_PROMPT,
            tools=TOOLS,
            input=input_list,
        )

    return response.output_text


# Gradio 6.x always uses the {'role', 'content'} messages format for history
# (the older tuple format and the `type=` argument were removed), which is why
# `respond()` above already expects `history` in that shape.
with gr.Blocks(theme="allenai/gradio-theme") as demo:
    gr.HTML(
        """
        <div style='display: flex; align-items: center; justify-content: center; gap: 10px;'>
            <img src='https://upload.wikimedia.org/wikipedia/commons/thumb/9/9f/202210_nematode_adult_female.svg/960px-202210_nematode_adult_female.svg.png'
                 style='height: 32px; width: auto;'>
            <h1 style='margin: 0;'>Tadiana</h1>
        </div>
        """
    )
    chatbot = gr.Chatbot(
        placeholder=(
            "<strong>Hey, I'm Tadiana</strong><br>"
            "Ask me to look up a gene, dig through the lab's own papers, "
            "or check what's new in the literature. happy to help with any of it :) "
        )
    )
    gr.ChatInterface(fn=respond, chatbot=chatbot)

if __name__ == "__main__":
    demo.launch(share=True)