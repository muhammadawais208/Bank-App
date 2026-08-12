from typing import List, Dict, Any
from repositories.audit_repository import AuditRepository

class AuditService:
    
    @staticmethod
    def get_audit_logs(limit: int = 100) -> List[Dict[str, Any]]:
        """Retrieves audit logs (for Admin)."""
        return AuditRepository.get_all_logs(limit)
