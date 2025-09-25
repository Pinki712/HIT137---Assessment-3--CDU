from abc import ABC, abstractmethod

class BaseModel(ABC):
    """Abstract Base Model for all AI Models"""

    def __init__(self, name, category, description):
        self._name = name                  # encapsulation (_protected)
        self._category = category
        self._description = description

    @abstractmethod
    def predict(self, user_input):
        pass

    def get_info(self):
        return {
            "name": self._name,
            "category": self._category,
            "description": self._description
        }
