from services.llm import ask_llm

def run(task: str):
    prompt = f'''
    Generate Vue3 + Element Plus frontend code for:
    {task}
    '''
    return ask_llm(prompt)
