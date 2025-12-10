import httpx
from httpx import Timeout
from fastapi import HTTPException,status

from config import HTTP_TIMEOUT


async def post_request(url: str, payload: dict, headers: dict):
    try:
        async with httpx.AsyncClient(timeout= Timeout(HTTP_TIMEOUT)) as client:
            response = await client.post(
                url,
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


async def get_request(url: str, headers: dict, params: dict):
    try:
        async with httpx.AsyncClient(timeout= Timeout(HTTP_TIMEOUT)) as client:
            response = await client.get(
                url,
                params= params,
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