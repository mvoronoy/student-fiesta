#
#  Fix violation of Interface Segregation Principle (ISP)
# Clients should not be forced to depend on methods they do not use.
#
# Було: SimplePrinter мусив реалізовувати scan/fax і кидав NotImplementedError.
# Стало: три вузькі інтерфейси; клас реалізує лише потрібні.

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


class MultiFunctionDevice(Printer, Scanner, Fax):
    def print_document(self):
        print("Printing document")

    def scan_document(self):
        print("Scanning document")

    def fax_document(self):
        print("Faxing document")


if __name__ == "__main__":
    SimplePrinter().print_document()

    mfp = MultiFunctionDevice()
    mfp.print_document()
    mfp.scan_document()
    mfp.fax_document()