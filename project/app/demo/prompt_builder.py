from ..prompts.demo_semi_structure_prompt import demo_semi_structure_prompt

def build_prompt(step_prompt, context) -> list[dict[str, str]]:        
    # history = context.items()
    # history = reversed(history)
    # print("history:", history)
    # print("User prompt:", step_prompt)
    return [
        {"role": "system", "content": demo_semi_structure_prompt},
        {"role": "user", "content": step_prompt}
    ]
