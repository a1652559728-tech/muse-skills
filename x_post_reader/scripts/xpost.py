#!/usr/bin/env python3
"""Read a public X post via the FxTwitter public mirror API. No login, no key.
Usage: xpost.py <x.com status URL or bare post id>
Prints author, date, text, article text if present, and engagement counts.
Only public posts work. Read-only: never likes, follows, or replies.
"""
import json
import re
import sys
import urllib.request

def parse(arg):
    m = re.search(r"(?:x\.com|twitter\.com)/([^/]+)/status/(\d+)", arg)
    if m:
        return m.group(1), m.group(2)
    if arg.isdigit():
        return "i", arg
    raise SystemExit("Give an x.com status URL or a bare post id.")

def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    handle, post_id = parse(sys.argv[1])
    url = f"https://api.fxtwitter.com/{handle}/status/{post_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "x-post-reader/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    tweet = data.get("tweet") or {}
    if not tweet:
        raise SystemExit(f"No tweet returned: code={data.get('code')} {data.get('message')}")
    author = tweet.get("author") or {}
    print(f"Author: {author.get('name')} (@{author.get('screen_name')})")
    print(f"Date: {tweet.get('created_at')}")
    print(f"URL: {tweet.get('url')}")
    print(f"Likes: {tweet.get('likes')}  Retweets: {tweet.get('retweets')}  "
          f"Replies: {tweet.get('replies')}  Views: {tweet.get('views')}")
    print("\n--- Text ---")
    print(tweet.get("text") or "")
    article = tweet.get("article") or {}
    if article:
        print("\n--- Article ---")
        print(article.get("title") or "")
        content = article.get("content") or {}
        blocks = content.get("blocks") or []
        for block in blocks:
            text = block.get("text") or ""
            if text.strip():
                print(text)
    quote = tweet.get("quote") or {}
    if quote:
        qa = quote.get("author") or {}
        print(f"\n--- Quoted: {qa.get('name')} (@{qa.get('screen_name')}) ---")
        print(quote.get("text") or "")

if __name__ == "__main__":
    main()
