from services.llm import ask_llm

def run(task: str):
    prompt = f'''
    Generate Apache deployment config, SSL config and deployment steps for:
    {task}
    '''
    return ask_llm(prompt)
