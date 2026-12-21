#!/usr/bin/env python3
"""Module that changes the topics of school documents in MongoDB"""


def update_topics(mongo_collection, name, topics):
    """Set the topics of every document in mongo_collection
    whose name matches the given name"""
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
