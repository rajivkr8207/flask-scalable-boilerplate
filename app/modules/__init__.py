# Module package init
from app.modules.health import health_bp
from app.modules.todo import todo_bp

__all__ = ["health_bp", "todo_bp"]