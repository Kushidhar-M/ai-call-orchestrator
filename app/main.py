# from services.bland_client import make_call
# from schemas import CallRequest,

# import asyncio

# async def main():
#     call = CallRequest(
#         phone_number= '+91 9701068798',
#         task= 'just a test call'
#     )
#     await make_call(call)

# if __name__ == '__main__':
#     asyncio.run(main())


from schemas import CallRequest,CallAnalyze,CallList
from services.bland_client import make_call,analyze_calls,end_call,list_calls,details

from fastapi import FastAPI,Depends


app = FastAPI()

@app.get('/',tags=['Home'])
def check():
    return {'status' : 'working'}

@app.post('/call')
async def create_call(call: CallRequest):
    result = await make_call(call)
    
    return {
        'message' : 'call request initiated',
        'bland response' : result
    }

@app.post('/analyze')
async def analyze_call(call: CallAnalyze):
    result = await analyze_calls(call)

    return {
        'message' : 'call analysis initiated',
        'bland response' : result
    } 

@app.post('/endcall')
async def stop_call(call_id: str):
    result = await end_call(call_id)

    return {
        'message' : 'Call End Request initiated',
        'bland response' : result
    }


@app.get('/list')
async def get_list(list: CallList = Depends()):
    result = await list_calls(list)

    return result 


@app.get('/details')
async def call_details(call_id: str):
    result = await details(call_id)

    return result