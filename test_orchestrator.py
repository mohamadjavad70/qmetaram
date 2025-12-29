import asyncio
from modules.module_multi_session import SessionManager
from modules.module_fast_core import MathAI, eval_math

session_manager = SessionManager()
math_ai = MathAI()

class OrchestratorV2:

    @staticmethod
    def handle(message, session_id=None):
        if any(op in message for op in ["+", "-", "*", "/"]):
            try:
                result = eval_math(message)
                return {"session": session_id, "engine": "fast_math", "output": result}
            except:
                return {"session": session_id, "engine": "fast_math", "output": "Error"}

        import uuid
        if session_id is None:
            session_id = str(uuid.uuid4())

        loop = asyncio.get_event_loop()
        response = loop.run_until_complete(
            session_manager.handle_message(session_id, message)
        )
        return {"session": session_id, "engine": "llama_local", "language": "auto", "output": response["output"]}

# تست
print(OrchestratorV2.handle("5 + 7"))
