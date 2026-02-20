from enum import Enum

class Label(Enum):
    USER_ACTION = {"id": "L0", "name": "User Action", "source": "regex"}
    SYSTEM_NOTIFICATION = {"id": "L1", "name": "System Notification", "source": "regex"}

    WORKFLOW_ERROR = {"id": "L2", "name": "Workflow Error", "source": "llm"}
    DEPRECATION_WARNING = {"id": "L3", "name": "Deprecation Warning", "source": "llm"}

    UNKNOWN = {"id": "L4", "name": "Unclassified", "source": "system"}
