import json
from typing import Literal

from .prompt_builder import build_prompt
from .schema import ConversationState, DemoUserInput
from .redis import load_state, save_state
from .validators import validate_output
from ..prompts.demo_semi_structure_prompt import state_machine
from ..services.openrouter_service import get_demo_gpt_response, summarize_text


state_machine_options: list[str] = [
    "ebook_titles",
    "webinar_title",
    "optin_benefits",
    "reels",
    "wrapup"
]

StateLiteral = Literal[
    "ebook_titles",
    "webinar_title",
    "optin_benefits",
    "reels",
    "wrapup"
]

def _get_next_state(cur_state: StateLiteral | None = None) -> str:
    if not cur_state:
        return state_machine_options[0]
    if cur_state == "ebook_titles":
        return state_machine_options[1]
    if cur_state == "webinar_title":
        return state_machine_options[2]
    if cur_state == 'optin_benefits':
        return state_machine_options[3]
    if cur_state == "reels":
        return state_machine_options[4]
    


async def demo_controller(dep):
    request = dep.get("request_schema")
    user = dep.get("user")
    db = dep.get('db')
    session = dep.get('session')

    # Handle explicit selections
    user_input = DemoUserInput(**(request))
    
    state = load_state(user.id, session.id)
    step_prompt = user_input.question
    context = state.data.copy()
    messages = build_prompt(step_prompt, context)
    raw = await get_demo_gpt_response(messages=messages)
    
    # Save and advance
    next_state = _get_next_state(state.step)
    state.data[state.step] = {
        "user": user_input.question,
        "assistant": raw
    }
    state.step = next_state
    save_state(state, user.id, session.id)

    return {"result": raw}