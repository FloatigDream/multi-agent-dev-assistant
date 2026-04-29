from services.llm import ask_llm

def run(code: str):
    prompt = f'''
    Review the following generated code and suggest improvements:

    {code}
    '''
    return ask_llm(prompt)
