import json
from urllib.parse import urlparse, parse_qs

# Example 1: parts of a URL
url = urlparse("http://localhost:8000/posts?limit=2")
print(url.scheme, url.hostname, url.port)
print(url.path)
print(parse_qs(url.query))

# Example 2: methods and intent
operations = {
    "GET": "read",
    "POST": "create",
    "PUT": "replace/update",
    "DELETE": "remove",
}
for method, intent in operations.items():
    print(method, intent)

# Example 3: status and body
status = 201
body = '{"id": "p1", "title": "Hello"}'
if 200 <= status < 300:
    post = json.loads(body)
    print(post["title"])
print(status == 204)

# Example 4: headers and origins
headers = {"Content-Type": "application/json"}
origin = "http://localhost:5173"
api_origin = "http://localhost:8000"
print(headers["Content-Type"])
print(origin == api_origin)
