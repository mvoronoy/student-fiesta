#   Замість одного великого інтерфейсу є кілька маленьких.
from abc import ABC, abstractmethod


class Printer(ABC):
    @abstractmethod
    def print_document(self):
        pass


class Scanner(ABC):
    @abstractmethod
    def scan_document(self):
        pass


class Fax(ABC):
    @abstractmethod
    def fax_document(self):
        pass


class SimplePrinter(Printer):
    def print_document(self):
        print("Printing document")


class MultiFunctionMachine(Printer, Scanner, Fax):
    def print_document(self):
        print("Printing document")

    def scan_document(self):
        print("Scanning document")

    def fax_document(self):
        print("Faxing document")


SimplePrinter().print_document()

machine = MultiFunctionMachine()
machine.print_document()
machine.scan_document()
machine.fax_document()