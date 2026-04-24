from typing import Generator as Gen
import random as rnd


def gen_event() -> Gen[tuple[str, str]]:
    new_list = ['bob',
                'alice',
                'dylan',
                'charlie']
    act_list = ['move',
                'grab',
                'use',
                'swim',
                'run',
                'climb',
                'release',
                'sleep',]
    while True:
        yield (rnd.choice(new_list), rnd.choice(act_list))


def consume_event(event_list: list) -> Gen[int]:
    while len(event_list) > 0:
        event = rnd.choice(event_list)
        event_list.remove(event)
        yield event


if __name__ == "__main__":
    stream = gen_event()
    print("=== Game Data Stream Processor ===")
    for i in range(0, 1000):
        tup = next(stream)
        print(f"Event {i}: Player {tup[0]} did action {tup[1]}")
    new_list: list[tuple[str, str]] = []
    for i in range(0, 11):
        new_list.append(next(stream))
    print(f"Built list of 10 events: {new_list}")
    for i in consume_event(new_list):
        print(f"Got event from list: {i}")
        print(f"Remains in list: {new_list}")
