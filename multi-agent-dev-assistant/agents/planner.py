from services.llm import ask_llm

def run(task: str):
    prompt = f'''
    Analyze this software requirement and split it into tasks:
    {task}

    Return:
    1. frontend tasks
    2. backend tasks
    3. deployment tasks
    '''
    return ask_llm(prompt)
