from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import FileResponse, JSONResponse
import httpx

app = FastAPI(title="Task 4 Demo UI")

TASK3_API = "http://127.0.0.1:8000"


@app.get("/")
def home():
    return FileResponse("index.html")


async def forward_request(method, path, data=None):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.request(
                method,
                f"{TASK3_API}{path}",
                json=data
            )

        return JSONResponse(
            content=response.json(),
            status_code=response.status_code
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Task 3 backend is not running"
        )


@app.post("/run")
async def run_agent(request: Request):
    data = await request.json()
    return await forward_request("POST", "/run", data)


@app.get("/pending-actions")
async def pending_actions():
    return await forward_request("GET", "/pending-actions")


@app.post("/pending-actions/{action_id}/approve")
async def approve_action(action_id: int):
    return await forward_request(
        "POST",
        f"/pending-actions/{action_id}/approve"
    )


@app.post("/pending-actions/{action_id}/reject")
async def reject_action(action_id: int):
    return await forward_request(
        "POST",
        f"/pending-actions/{action_id}/reject"
    )


@app.get("/runs/{run_id}")
async def get_run(run_id: str):
    return await forward_request("GET", f"/runs/{run_id}")


@app.get("/usage")
async def usage():
    return await forward_request("GET", "/usage")