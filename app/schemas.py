from pydantic import BaseModel

class CallRequest(BaseModel):

    phone_number : str
    task : str 
    voice : str = 'Derek'
    first_sentence : str = ""
    summary_prompt : str = 'summarize this call in 2-3 sentences'



class CallAnalyze(BaseModel):

    goal : str
    questions : list[list[str]] | None = None
    call_id : str