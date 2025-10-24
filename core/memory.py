from typing import Any, Dict

class Memory:
    """Simple in-process blackboard. Swap with Redis later if needed."""
    def __init__(self) -> None:
        self._store: Dict[str, Any] = {}

    def save(self, key: str, value: Any) -> None:
        self._store[key] = value

    def get(self, key: str, default=None) -> Any:
        return self._store.get(key, default)

    def dump(self) -> Dict[str, Any]:
        return dict(self._store)
