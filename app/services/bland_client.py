import httpx
from httpx import Timeout
from fastapi import HTTPException,status


from config import API_KEY,BLAND_CALL_URL,HTTP_TIMEOUT, ANALYZE_URL
from schemas import CallRequest,CallAnalyze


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

    try:
        async with httpx.AsyncClient(timeout= Timeout(HTTP_TIMEOUT)) as client:
            response = await client.post(
                BLAND_CALL_URL,
                json= payload, 
                headers= headers
        )
            
        if response.status_code >= 400:
            print('BLAND ERROR:', response.text)
            raise HTTPException(
                status_code=response.status_code,
                details = response.text
            )
    
        return response.json()
    
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail= 'Bland API timed out'
            )

    except httpx.RequestError as e:
        print(f'Network error: {e}')
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail= 'Bland AI unreachable'
        )
    
    except Exception as e:
        print(f'unexpected error: {e}')
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= 'unexpected error'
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

    try:
        async with httpx.AsyncClient(timeout= Timeout(HTTP_TIMEOUT)) as client:
            response = await client.post(
                URL,
                json= payload,
                headers= headers
            )

        if response.status_code >= 400:
            print('BLAND ERROR:', response.text)
            raise HTTPException(
                status_code=response.status_code,
                detail = response.text
            )

        return response.json()
    
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail= 'Bland API timed out'
            )

    except httpx.RequestError as e:
        print(f'Network error: {e}')
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail= 'Bland AI unreachable'
        )
    
    except Exception as e:
        print(f'unexpected error: {e}')
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= 'unexpected error'
        )