#!/usr/bin/env python3
from core.auth import Auth
from services.engagement import run_engagement_loop


def main():
    print("Memuat session cookies...")
    auth = Auth()
    print(f"  User ID: {auth.ds_user_id}")
    run_engagement_loop(auth)


if __name__ == "__main__":
    main()
