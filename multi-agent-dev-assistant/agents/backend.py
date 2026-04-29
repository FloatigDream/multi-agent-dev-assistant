from services.llm import ask_llm

def run(task: str):
    prompt = f'''
    Generate ThinkPHP8 backend API code for:
    {task}
    '''
    return ask_llm(prompt)
