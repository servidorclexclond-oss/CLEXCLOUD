from datetime import datetime, timezone
import os
import psutil

def get_system_status():
    result = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "python_pid": os.getpid(),
        "cpu_percent": None,
        "memory": None,
        "disk": None,
    }
    try:
        result["cpu_percent"] = psutil.cpu_percent(interval=0.2)
    except Exception:
        pass
    try:
        memory = psutil.virtual_memory()
        result["memory"] = {
            "total_bytes": memory.total,
            "available_bytes": memory.available,
            "used_percent": memory.percent,
        }
    except Exception:
        pass
    try:
        disk = psutil.disk_usage("/")
        result["disk"] = {
            "total_bytes": disk.total,
            "free_bytes": disk.free,
            "used_percent": disk.percent,
        }
    except Exception:
        pass
    return result
