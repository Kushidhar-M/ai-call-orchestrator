from config import API_KEY,HTTP_TIMEOUT
from config import BLAND_CALL_URL, ANALYZE_URL,STOP_CALL_URL,CALL_DETAILS_URL
from schemas import CallRequest,CallAnalyze,CallList
from utils.http_client import post_request, get_request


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



async def end_call(call_id: str):

    headers = {
        'authorization' : f'Bearer {API_KEY}',
        'Content-Type' : 'application/json'
    }

    URL = STOP_CALL_URL.format(call_id = call_id)

    print('Sending request to Bland....')


    return await post_request(
        url= URL,
        payload= None,
        headers= headers,
        timeout= HTTP_TIMEOUT
    )


async def list_calls(list: CallList):

    headers = {
        'authorization' : f'Bearer {API_KEY}',
        'Content-Type' : 'application/json'
    }

    params = {
        'from_number' : list.from_number,
        'to_number' : list.to_number,
        'limit' : list.limit
    }

    URL = BLAND_CALL_URL

    return await get_request(
        url= URL,
        headers= headers,
        params= params,
        timeout= HTTP_TIMEOUT
    )

async def details(call_id: str):

    headers = {
        'authorization' : f'Bearer {API_KEY}',
        'Content-Type' : 'application/json'
    }

    URL = CALL_DETAILS_URL.format(call_id = call_id)

    return await get_request(
        url= URL,
        headers= headers,
        params= None,
        timeout= HTTP_TIMEOUT
    )
