#!/usr/bin/env python3
"""Module that finds schools by topic in a MongoDB collection"""


def schools_by_topic(mongo_collection, topic):
    """Return the list of schools in mongo_collection
    that have the given topic"""
    return list(mongo_collection.find({"topics": topic}))
