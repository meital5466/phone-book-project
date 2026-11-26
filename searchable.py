from abc import ABC, abstractmethod


class Searchable(ABC):
    @abstractmethod
    def search_contact(self, name):
        pass