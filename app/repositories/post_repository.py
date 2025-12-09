from bson import ObjectId
from app.db.mongo import db
from app.models.post_model import PostModel


class PostRepository:
    collection = db.posts

    async def create(self, post: PostModel) -> str:
        result = await self.collection.insert_one(post.to_mongo())
        return str(result.inserted_id)

    async def get_by_id(self, post_id: str):
        doc = await self.collection.find_one({"_id": ObjectId(post_id)})
        if not doc:
            return None

        doc["id"] = str(doc["_id"])
        del doc["_id"]
        return doc
