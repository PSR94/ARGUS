def enqueue_local_eval(payload: dict) -> dict:
    return {"queued": False, "mode": "inline", "payload": payload}
