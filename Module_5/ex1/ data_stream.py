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


class DataStream:
    def __init__(self, processor: list[DataProcessor]) -> None:
        self.processor = processor

    def register_processor(self, proc: DataProcessor) -> None:
        self.processor.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for data in stream:
            processed = False

            for proc in self.processor:
                if proc.validate(data):
                    proc.ingest(data)
                    processed = True
                    break

            if not processed:
                print(f"DataStream error - "
                      f"Can't process element in stream {data}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.processor:
            print("No processor found, no data")

        for proc in self.processor:
            name = proc.__class__.__name__.replace("Processor", " Processor")
            items = proc.count
            remaining = len(proc.storage)

            print(f"{name}: total {items} items processed, "
                  f"remaining {remaining} on processor")


def main() -> None:
    processors = DataStream([])

    processors.print_processors_stats()
    print("\nRegistering Numeric Processor")

    num = NumericProcessor()

    processors.register_processor(num)
    first_list = ['Hello world', [3.14, -1, 2.71],
                  [{'log_level': 'WARNING', 'log_message':
                    'Telnet access! Use ssh instead'},
                  {'log_level': 'INFO',
                   'log_message': 'User wil isconnected'}],
                  42, ['Hi', 'five']]

    print(f"Send first batch of data on stream: {first_list}")
    processors.process_stream(first_list)
    processors.print_processors_stats()

    print("\nRegistering other data processors")
    text_proc = TextProcessor()
    log_proc = LogProcessor()
    print("Send the same batch again")
    processors.register_processor(text_proc)
    processors.register_processor(log_proc)
    processors.process_stream(first_list)

    processors.print_processors_stats()
    processors.print_processors_stats

    print("\nConsume some elements from the "
          "data processors: Numeric 3, Text 2, Log 1")
    for _ in range(3):
        num.output()

    for _ in range(2):
        text_proc.output()

    log_proc.output()
    processors.print_processors_stats()


if __name__ == '__main__':
    main()
