from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError, DBAPIError
import time
from functools import wraps
from app.core.logging import logger

def with_transaction_retry(max_retries: int = 3, backoff_base: float = 0.1):
    """Decorator for transaction retry logic with exponential backoff"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(max_retries + 1):
                try:
                    result = await func(*args, **kwargs)
                    return result
                except (OperationalError, DBAPIError) as e:
                    if attempt == max_retries:
                        logger.error(
                            f"Transaction failed after {max_retries} attempts: {str(e)}"
                        )
                        raise
                    
                    sleep_time = backoff_base * (2 ** attempt)
                    logger.warning(
                        f"Transaction attempt {attempt + 1} failed, retrying in {sleep_time}s"
                    )
                    time.sleep(sleep_time)
                    
                    # Get fresh session if available
                    if any(isinstance(arg, Session) for arg in args):
                        for arg in args:
                            if isinstance(arg, Session):
                                arg.rollback()
            
            raise Exception("Maximum transaction retries exceeded")
        return wrapper
    return decorator
