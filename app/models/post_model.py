from typing import Optional
from bson import ObjectId


class PostModel:
    def __init__(self, title: str, content: str, id: Optional[str] = None):
        self.id = id
        self.title = title
        self.content = content

    def to_mongo(self):
        data = {
            "title": self.title,
            "content": self.content,
        }
        return data
