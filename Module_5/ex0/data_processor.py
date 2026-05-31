from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self.storage: list[tuple[int, str]] = []
        self.count: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        return self.storage.pop(0)


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True

        if isinstance(data, list):
            return all(isinstance(item, (int, float)) for item in data)

        return False

    def ingest(self, data: int | float | list[Any]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, list):
            for item in data:
                self.storage.append((self.count, str(item)))
                self.count += 1

        else:
            self.storage.append((self.count, str(data)))
            self.count += 1


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)

        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper string data")

        if isinstance(data, list):
            for item in data:
                self.storage.append((self.count, item))
                self.count += 1
        else:
            self.storage.append((self.count, data))
            self.count += 1


class LogProcessor(DataProcessor):
    def __init__(self):
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return all(isinstance(k, str) and
                       isinstance(v, str) for k, v in data.items())

        if isinstance(data, list):
            for item in data:
                if not isinstance(item, dict):
                    return False
                if not all(isinstance(k, str) and
                           isinstance(v, str) for k, v in item.items()):
                    return False
            return True

        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        if isinstance(data, list):
            for item in data:
                self.storage.append((self.count, str(item)))
                self.count += 1
        else:
            self.storage.append((self.count, str(data)))
            self.count += 1


def main() -> None:
    print("=== Code Nexus - Data Processor ===")
    print("Testing Numeric Processor...")
    num = NumericProcessor()
    print("Trying to validate input '42':", num.validate(42))
    print("Trying to validate input 'Hello':", num.validate("Hello"))
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num.ingest('foo')
    except Exception as e:
        print(f"Got exception: {e}")
    lst = [10, 20, 3, 42, 51]
    print(f"Processing data: {lst}")
    num.ingest(lst)
    print("Extracting 3 values...")
    for i in range(3):
        k, v = num.output()
        print(f"Numeric value {k}: {v}")

    print("\nTesting Text Processor...")
    txt = TextProcessor()
    print("Trying to validate input '42':", txt.validate(42))
    print("Trying to validate input 'Hello':", txt.validate("Hello"))
    list_txt = ["Hello", "Nexus", "World"]
    txt.ingest(list_txt)
    print(f"Processing data: {list_txt}")
    print("Extracting 1 value...")
    k, v = txt.output()
    print(f"Text value {k}: {v}")

    print("\nTesting Log Processor...")
    log = LogProcessor()
    print("Trying to validate input '42':", log.validate(42))
    print("Trying to validate input 'dict['log_message': 'WARNING']':",
          log.validate({'log_message': 'WARNING'}))
    list_log = [{"Log_message": "Warning"},
                {"Connection": "OK"},
                {"Password": "Wrong passwd"},
                {"Enter to the world": "42"}]
    log.ingest(list_log)
    print(f"Processing data: {list_log}")
    print("Extracting all value...")
    for i in range(len(list_log)):
        k, v = log.output()
        print(f"Log entry {k}: {v}")


if __name__ == '__main__':
    main()
