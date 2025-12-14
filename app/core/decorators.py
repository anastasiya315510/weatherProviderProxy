import time
import functools
from contextvars import ContextVar
from app.core.logging import get_logger

# Context variable to store request_id
request_id_ctx: ContextVar[str] = ContextVar("request_id", default="Correlation id not set")


def set_request_id(request_id: str):
    request_id_ctx.set(request_id)


def get_request_id() -> str | None:
    return request_id_ctx.get()


def log_execution_aspect(logger):
    """
    Decorator factory for logging function execution with correlation ID.
    Works for any function signature (no hardcoded args).
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.perf_counter()
            correlation_id = get_request_id()

            # Attempt to detect 'city' from kwargs or args
            city = kwargs.get("city")
            if city is None:
                # Look for first string argument (skip 'self')
                for arg in args[1:] if len(args) > 1 else []:
                    if isinstance(arg, str):
                        city = arg
                        break

            try:
                # Call the actual function
                result = func(*args, **kwargs)
                duration_ms = int((time.perf_counter() - start_time) * 1000)

                # Determine source/upstream_status if result is dict
                source = result.get("source") if isinstance(result, dict) else None
                upstream_status = None
                if source == "upstream" and "data" in result:
                    # If status_code is not included yet, try to add it
                    if "status_code" in result["data"]:
                        upstream_status = result["data"]["status_code"]

                # Log structured info
                logger.info(
                    f"{func.__name__}_completed",
                    extra={
                        "extra": {
                            "request_id": correlation_id,
                            "city": city,
                            "source": source,
                            "upstream_status": upstream_status,
                            "duration_ms": duration_ms,
                        }
                    },
                )

                return result

            except Exception as e:
                duration_ms = int((time.perf_counter() - start_time) * 1000)
                logger.error(
                    f"{func.__name__}_failed",
                    extra={
                        "extra": {
                            "request_id": correlation_id,
                            "city": city,
                            "args": args,
                            "kwargs": kwargs,
                            "duration_ms": duration_ms,
                            "error": str(e),
                        }
                    },
                )
                raise

        return wrapper

    return decorator
