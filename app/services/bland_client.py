from config import API_KEY,BLAND_CALL_URL,HTTP_TIMEOUT, ANALYZE_URL
from schemas import CallRequest,CallAnalyze
from utils.http_client import post_request


async def make_call(call_data: CallRequest):

    headers = {
        'authorization' : f'Bearer {API_KEY}',
        'Content-Type' : 'application/json'
    }

    payload = {
        'phone_number' : call_data.phone_number,
        'task' : call_data.task,
        'voice' : call_data.voice,
        'first_sentence' : call_data.first_sentence,
        'summary_prompt' : call_data.summary_prompt 
    }

    print('Sending request to Bland...')

    return await post_request(
        url= BLAND_CALL_URL,
        payload= payload,
        headers= headers,
        timeout= HTTP_TIMEOUT
    )



async def analyze_calls(analyze: CallAnalyze):

    headers = {
        'authorization' : f'Bearer {API_KEY}',
        'Content-Type' : 'application/json'
    }

    payload = {
        'goal' : analyze.goal,
        'questions' : analyze.questions
    }

    URL = ANALYZE_URL.format(call_id = analyze.call_id)

    print('Sending request to Bland....')

    return await post_request(
        url= URL,
        payload= payload,
        headers= headers,
        timeout= HTTP_TIMEOUT
    )