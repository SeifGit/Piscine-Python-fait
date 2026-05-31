from abc import ABC, abstractmethod
from typing import Any, Protocol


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
                log_str = f"{item['log_level']}: {item['log_message']}"
                self.storage.append((self.count, log_str))
                self.count += 1
        else:
            log_str = f"{data['log_level']}: {data['log_message']}"
            self.storage.append((self.count, log_str))
            self.count += 1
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


class ExportPlugin (Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.processor:
            extract = []

            for _ in range(nb):
                if proc.storage:
                    extract.append(proc.output())

            if extract:
                plugin.process_output(extract)


class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        output = [string for _, string in data]
        result = ",".join(output)
        print(result)


class JSONPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        output = [f'"item_{key}": "{value}"'for key, value in data]
        result = "{" + ", ".join(output) + "}"
        print(result)


def main() -> None:

    print("Code Nexus Data Pipeline ===")
    print("Initialize Data Stream")
    stream = DataStream([])
    stream.print_processors_stats()

    print("\nRegistering Processors")
    num_proc = NumericProcessor()
    text_proc = TextProcessor()
    log_proc = LogProcessor()

    stream.register_processor(num_proc)
    stream.register_processor(text_proc)
    stream.register_processor(log_proc)

    batch_1 = [
        'Hello world',
        [3.14, 1, 2.71],
        [{'log_level': 'WARNING', 'log_message':
          'Telnet access! Use ssh instead'},
         {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
        42,
        ['Hi', 'five']
    ]

    print(f"Send first batch of data on stream: {batch_1}")
    stream.process_stream(batch_1)
    stream.print_processors_stats()

    print("\nSend 3 processed data from"
          "each processor to a CSV plugin:")
    csv_plugin = CSVPlugin()
    stream.output_pipeline(3, csv_plugin)
    stream.print_processors_stats()

    batch_2 = [
        21,
        ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
        [{'log_level': 'ERROR', 'log_message': '500 server crash'},
         {'log_level': 'NOTICE', 'log_message':
          'Certificate expires in 10 days'}],
        [32, 42, 64, 84, 128, 168],
        'World hello'
    ]

    print("\nSend another batch of data:")
    stream.process_stream(batch_2)
    stream.print_processors_stats()

    print("\nSend 5 processed data from"
          "each processor to a JSON plugin:")
    json_plugin = JSONPlugin()
    stream.output_pipeline(5, json_plugin)
    stream.print_processors_stats()


if __name__ == '__main__':
    main()
