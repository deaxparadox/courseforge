import redis
import json

from .schema import ConversationState

r = redis.Redis(host="localhost", port=6379, decode_responses=True)


def _create_demo_key(*, user_id: str, session_id: str) -> str:
    return f"demo:user_id:{user_id}:session:{session_id}"


def load_state(user_id: str, session_id: str) -> ConversationState:
    _key = _create_demo_key(user_id=user_id, session_id=session_id)
    raw = r.get(f"{_key}")
    if raw:
        return ConversationState(**json.loads(raw))
    return ConversationState(user_id=user_id, session_id=session_id, step="ebook_titles")

def save_state(state: ConversationState, user_id, session_id):
    _key = _create_demo_key(user_id=user_id, session_id=session_id)
    r.set(f"{_key}", state.json(), ex=3600)
