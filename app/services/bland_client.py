import httpx
from httpx import Timeout


from config import API_KEY,BLAND_CALL_URL,HTTP_TIMEOUT, ANALYZE_URL
from schemas import CallRequest,CallAnalyze


async def make_call(call_data: CallRequest):

    headers = {
        'authorization' : f'Bearer {API_KEY}',
        'Content-Type' : 'application/json'
    }

    data = {
        'phone_number' : call_data.phone_number,
        'task' : call_data.task,
        'voice' : call_data.voice,
        'first_sentence' : call_data.first_sentence,
        'summary_prompt' : call_data.summary_prompt
        
    }

    print('Sending request to Bland...')

    try:
        async with httpx.AsyncClient(timeout= Timeout(HTTP_TIMEOUT)) as client:
            response = await client.post(
                BLAND_CALL_URL,
                json= data, 
                headers= headers
        )
    
        print('status code:', response.status_code)
        response.raise_for_status()
        # print(' raw response:', response.text)
    
        return response.json()
    
    except httpx.ReadTimeout:
        print('TimeOut Occured')

    except httpx.HTTPStatusError as e: 
        print('HTTP error:', e.response.text)

    except httpx.RequestError as e:
        print(f'Network error: {e}')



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

    async with httpx.AsyncClient() as client:
        response = await client.post(
            URL,
            json= payload,
            headers= headers
        )
    
    print('status code:', response.status_code)
    print(' raw response:', response.text)

    return response.json()