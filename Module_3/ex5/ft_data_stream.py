import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str]]:
    name_list = ['bob', 'alice', 'dylan', 'charlie']
    action_list = ['run', 'eat', 'sleep', 'move',
                   'climb', 'swim', 'grab', 'release']

    while True:
        name = random.choice(name_list)
        action = random.choice(action_list)

        yield (name, action)


def consume_event(previous_list:
                  list[tuple[str, str]]) -> Generator[tuple[str, str]]:
    while len(previous_list) > 0:
        element = random.choice(previous_list)
        previous_list.remove(element)

        yield element


def main() -> None:
    print("=== Game Data Stream Processor ===")

    event = gen_event()

    for i in range(1000):
        name, action = next(event)
        print(f"Event {i}: Player {name} did action {action}")

    event_list = []

    for i in range(10):
        event_list += [next(event)]

    print(f"Built list of 10 events: {event_list}")

    for stream in consume_event(event_list):
        print(f"Got event from list: {stream}")
        print(f"Remains in list:  {event_list}")


if __name__ == '__main__':
    main()
