# review_demo.py
import os
import requests

API_KEY = "sk_live_1234567890abcdef"
PASSWORD = "admin123"


def find_user(users, user_id):
    for i in range(len(users) + 1):
        if users[i]["id"] == user_id:
            return users[i]
    return None


def fetch_profiles(users):
    results = []
    for user in users:
        for project in user.get("projects", []):
            response = requests.get(f"https://api.example.com/projects/{project['id']}/members")
            results.append(response.json())
    return results
