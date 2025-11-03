from typing import List

from model import message


class MessageStore:
    messages: dict[int, List[message]] = {}