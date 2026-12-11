from .database import connect
import logging

logger = logging.getLogger(__name__)

def profile(employee_id, path=None):
    try:
        if not employee_id or not isinstance(employee_id, str):
            logger.warning(f"Invalid employee_id: {employee_id}")
            return None
        
        with connect(path) if path else connect() as conn:
            row = conn.execute("SELECT * FROM employees WHERE employee_id=?", (employee_id,)).fetchone()
            return dict(row) if row else None
    except Exception as e:
        logger.error(f"Error retrieving profile for {employee_id}: {e}")
        return None
