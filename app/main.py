from schemas import CallRequest,CallAnalyze,CallList
from services.bland_client import make_call,analyze_calls,end_call,list_calls,details

from fastapi import FastAPI,Depends

#imports for frontend 
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates


app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get('/',response_class=HTMLResponse,tags=['Home'])
def home(request: Request):
    return templates.TemplateResponse(
        'index.html',{
            'request' :request,
            'page_title' : 'home '
        }
    )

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