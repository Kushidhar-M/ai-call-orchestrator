from services.bland_client import make_call
from schemas import CallRequest

import asyncio

async def main():
    call = CallRequest(
        phone_number= '+91 9701068798',
        task= 'just a test call'
    )
    await make_call(call)

if __name__ == '__main__':
    asyncio.run(main())