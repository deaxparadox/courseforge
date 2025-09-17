import json

import tiktoken

from ..config import OPENROUTER_MODEL_OPENAI_GPT_4_1, OPENROUTER_MODEL_OPENAI_GPT_4O
from ..clients import (
    client_openrouter,
)
from ..prompts import vector_query_data_summarizer_prompt


async def count_tokens(text: str, model: str = OPENROUTER_MODEL_OPENAI_GPT_4O) -> int:
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))


def chunk_text(text: str, model: str = OPENROUTER_MODEL_OPENAI_GPT_4O, max_tokens: int = 2000):
    """Split text into ~max_tokens chunks using tiktoken."""
    enc = tiktoken.encoding_for_model(model)
    tokens = enc.encode(text)

    # Split tokens into batches
    for i in range(0, len(tokens), max_tokens):
        yield enc.decode(tokens[i:i+max_tokens])



async def summarize_text(text: str, model="gpt-4o", max_chunk_tokens=2000, summary_tokens=400) -> str:
    """Summarize large text in batches."""
    summaries = []

    chunk_text_iterator = chunk_text(text, model, max_chunk_tokens)
    # Step 1: Summarize each chunk
    for idx, chunk in enumerate(chunk_text_iterator, 1):
        response = client_openrouter.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": vector_query_data_summarizer_prompt},
                {"role": "user", "content": f"Summarize this text:\n\n{chunk}"}
            ],
            max_tokens=summary_tokens,
        )
        summaries.append(response.choices[0].message.content.strip())

    # Step 2: Summarize the summaries (if multiple)
    if len(summaries) > 1:
        combined = "\n\n".join(summaries)
        response = client_openrouter.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful summarizer."},
                {"role": "user", "content": f"Combine and condense these summaries into one clear summary:\n\n{combined}"}
            ],
            max_tokens=summary_tokens,
        )
        return response.choices[0].message.content.strip()
    
    return summaries[0]




async def get_gpt_response(
    *, 
    prompt_template: str | None = None, 
    placeholders: dict | None = None, 
    question: str | None = None,
    system_prompt: str | None = None,
    history: list[dict] | None = None
) -> tuple[str, str]:
    
    msg = []
    msg_with_hist = []
    
    if history:
        msg_with_hist += history
        
    if prompt_template and placeholders:
        prompt = prompt_template.format(**placeholders)
        msg_with_hist = [{"role": "user", "content": prompt}]
        msg = [{"role": "user", "content": prompt}]
    
    if question:
        msg_with_hist.append({"role": "user", "content": question})
        msg.append({"role": "user", "content": question})
    
    if system_prompt:
        msg_with_hist.insert(0, {"role": "system", "content": system_prompt})
        msg.insert(0, {'role': "system", "content": system_prompt})
        
    # print("Token input token with history", await count_tokens(json.dumps(msg_with_hist)))
    # print("Token input token", await count_tokens(json.dumps(msg)))
        
    response = client_openrouter.chat.completions.create(
        model=OPENROUTER_MODEL_OPENAI_GPT_4O,
        messages=msg_with_hist
    )
    return msg, response.choices[0].message.content 



async def get_demo_gpt_response(
    *,
    messages: str 
):
    resp = await client_openrouter.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7
    )
    return resp.choices[0].message.content
        
    # response = client_openrouter.chat.completions.create(
    #     model=OPENROUTER_MODEL_OPENAI_GPT_4O,
    #     messages=msg_with_hist
    # )
    # return msg, response.choices[0].message.content 
