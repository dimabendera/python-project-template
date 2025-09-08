import os
from rest import application
from configs import config
import uvicorn

app = application.get_application()


def run_api():
    uvicorn.run("server:app",
                host=config.api.host,
                port=int(os.environ.get('PORT', config.api.port)),
                reload=os.environ.get('DEBUG', config.api.debug))


if __name__ == "__main__":
    run_api()
