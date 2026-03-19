from datetime import datetime
import socket
import shutil

def get_time():
   return {"time": datetime.now().isoformat()}

def get_hostname():
   return {"hostname": socket.gethostname()}

def get_disk():
   total, used, free = shutil.disk_usage("C:\\")
   return {
       "total": total,
       "used": used,
       "free": free
   }
