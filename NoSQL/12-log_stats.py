#!/usr/bin/env python3
"""Module that provides some stats about Nginx logs stored in MongoDB"""
from pymongo import MongoClient


def log_stats(nginx_collection):
    """Print stats about the Nginx logs in nginx_collection"""
    methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]

    print("{} logs".format(nginx_collection.count_documents({})))
    print("Methods:")
    for method in methods:
        count = nginx_collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))

    status_check = nginx_collection.count_documents(
        {"method": "GET", "path": "/status"}
    )
    print("{} status check".format(status_check))


if __name__ == "__main__":
    client = MongoClient('mongodb://127.0.0.1:27017')
    log_stats(client.logs.nginx)
