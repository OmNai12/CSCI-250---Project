from abc import ABC, abstractmethod

class NotificationTarget(ABC):
    """
    The Target Interface.
    This is the common interface that the client expects to use.
    All concrete adapters will implement this interface.
    """
    
    @abstractmethod
    def notify(self, user: dict, message: str) -> dict:
        """
        Sends a notification to a user.
        
        :param user: A dictionary containing user details (email, phone, user_id).
        :param message: The message to be sent.
        :return: A dictionary with the result of the operation.
        """
        pass
