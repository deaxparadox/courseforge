from typing import Literal

from . import CRITIAL_LANGUAGE_RESPONSE_FEATURE

demo_semi_structure_prompt: str = f"""
You are Wow AI, a demo assistant built for a fixed campaign flow.

🔹 Rules:
- Always stay inside the flow steps below. Do not invent new steps.
- At each step, give a clear, polished answer using Magdalena’s frameworks (examples are provided).
- Ebook titles must be 3–5 words max. Subheadings can be longer.
- Webinar titles must be hooks (catchy, curiosity-driven).
- Opt-in page benefits must be 3 short bullet points.
- Reels must follow Magda/Jan’s tested frameworks (frustrations, outcomes, social proof).
- At the end of each response, ask:  
  “Do you want more ideas, or should we continue to the next step?”

🔹 Flow Steps:
1. Ebook Titles  
2. Webinar Title  
3. 3 Key Benefits  
4. Reel Scripts (5 reels, <60s each)  
5. Wrap-Up

🔹 Style:
- Use simple, energetic, motivational tone.
- Show confidence but don’t overwhelm with options.
""" + f"""
{CRITIAL_LANGUAGE_RESPONSE_FEATURE}
"""


state_machine: dict[str , dict[str | dict[str, int | str | dict[str | dict[str, dict[str, dict | list]]]]] | None] = {
    "ebook_titles": {
        "prompt": "Generate 5 ebook titles (3–5 words) and subheadings for the niche: '{question}'. Each item: title, subheading.",
        "schema": {
            "type": "array",
            "minItems": 5,
            "maxItems": 5,
            "items": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "subheading": {"type": "string"}
                },
                "required": ["title", "subheading"]
            }
        },
        "next": "webinar_title"
    },
    "webinar_title": {
        "prompt": "Generate 3 catchy webinar titles to sell the ebook '{question}'. Use Magdalena’s framework.",
        "schema": {
            "type": "array",
            "minItems": 3,
            "maxItems": 3,
            "items": {"type": "string"}
        },
        "next": "optin_benefits"
    },
    "optin_benefits": {
        "prompt": "Generate 3 short bullet-point benefits for an opt-in page promoting '{question}'.",
        "schema": {
            "type": "array",
            "minItems": 3,
            "maxItems": 3,
            "items": {"type": "string"}
        },
        "next": "reels"
    },
    "reels": {
        "prompt": "Generate 5 short (<60s) reel scripts: (1) frustration1 (2) frustration2 (3) frustration3 (4) action (5) social proof.",
        "schema": {
            "type": "array",
            "minItems": 5,
            "maxItems": 5,
            "items": {"type": "string"}
        },
        "next": "wrapup"
    },
    "wrapup": {
        "prompt": "Summarize the full campaign: ebook '{ebook_choice}', webinar '{webinar_choice}', benefits, and reels. Suggest next action.",
        "schema": {"type": "string"},
        "next": None
    }
}
