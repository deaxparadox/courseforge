from ..prompts.demo_semi_structure_prompt import demo_semi_structure_prompt

def build_prompt(step_def, context) -> list[dict[str, str]]:
    filled = step_def["prompt"]
    for k, v in context.items():
        filled = filled.replace(f"{{{{{k}}}}}", v)
    return [
        {"role": "system", "content": demo_semi_structure_prompt},
        {"role": "user", "content": filled}
    ]
