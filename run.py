"""Entry point for the Mazero UGC Content Agent server."""

import uvicorn

from ugc_agent.config import SERVER_HOST, SERVER_PORT

if __name__ == "__main__":
    uvicorn.run(
        "ugc_agent.server:app",
        host=SERVER_HOST,
        port=SERVER_PORT,
        reload=True,
    )
