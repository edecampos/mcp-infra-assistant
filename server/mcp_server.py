from fastapi import FastAPI
from server.tools import system_tools
import logging

logging.basicConfig(
   level=logging.INFO,
   format="%(levelname)s:%(name)s:%(message)s"
)
logger = logging.getLogger("mcp_server")


app = FastAPI()

@app.get("/")
def root():
   logger.info("GET /time called")
   return {"message": "MCP Infra Assistant Running"}
@app.get("/time")
def get_time():
   logger.info("GET /time called")
   return system_tools.get_time()
@app.get("/hostname")
def get_hostname():
   logger.info("GET /hostname called")
   return system_tools.get_hostname()
@app.get("/disk")
def get_disk():
   logger.info("GET /disk called")
   return system_tools.get_disk()
@app.get("/health")
def get_health():
   logger.info("GET /health called")
   return {
      "status": "ok"
   }
@app.get("/ready")
def get_ready():
   logger.info("GET /ready called")
   try:
      system_tools.get_time()
      return {"status": "ready"}
   except Exception:
      return {"status": "not ready"}
