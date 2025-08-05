"""
Client model for the billing system.

Defines the Client class used to store client information
such as name and client type.
"""
import dataclasses


@dataclasses.dataclass
class Client:
    """
    Represents a client with a name and client type.
    """
    def __init__ (self, name: str, client_type: str):
        self.name = name
        self.client_type = client_type
