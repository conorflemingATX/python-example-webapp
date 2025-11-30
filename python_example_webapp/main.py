from datetime import datetime
from aiohttp import web


async def time(request):
    dt = datetime.now()
    formatted_dt = dt.strftime("%A, %dth of %B %Y %I:%M:%S %p")
    return web.json_response({"time": formatted_dt})


def main():
    app = web.Application()
    app.add_routes([web.get("/", time)])
    web.run_app(app)
