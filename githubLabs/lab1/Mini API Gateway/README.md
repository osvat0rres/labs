# Mini API gateway

Python 3.8+, standard library only.

The project is a small link service, like a mini TinyURL. You give it a long link and get back a short code, and visiting that code sends you to the original page.

It puts several common data structures to work in one app, so you can explain why each is needed instead of only reciting how it works. It also covers full-stack basics: HTTP requests, status codes, input validation and testing. It's only the back end, though, with no web page or real database.

Creating a link (POST /links):

The rate limiter checks that you haven't made more than 20 requests in the last 60 seconds.
The app checks that the URL is valid.
If the link is new, it gets a code, is saved in the dictionaries and is added to the trie. If not, you get the existing code.

Visiting a link (GET /0):

The rate limiter checks you again.
The app looks for the code in the LRU cache, and if it isn't there, in the main dictionary.
It counts the click and redirects you.

Searching and ranking: /search?q=pyth walks the trie to find matching links, and /top uses a heap to pick the 10 with the most clicks.

One honest point an interviewer may raise: the cache doesn't make anything faster here, because the main dictionary is already in memory. In a real system, the links would be in a database, which is slower, and the cache would save trips to it.

A short way to present it: "I built a URL shortener in Python to practice hash maps, linked lists, queues, tries and heaps, with rate limiting and tests."


```
python -m unittest -v
python server.py
```

In another terminal (macOS/Linux shell):

```
curl -X POST localhost:8000/links -d '{"url":"https://python.org"}'
curl -i localhost:8000/0
curl "localhost:8000/search?q=pyth"
curl localhost:8000/top
```

On Windows, open /top and /search in a browser, and create links with PowerShell:

```
Invoke-RestMethod -Method Post http://localhost:8000/links -Body '{"url":"https://python.org"}'
```

## Complexity
| Operation | Structure | Time |
|---|---|---|
| Shorten / resolve | dict | O(L) / O(1) average, L = URL length |
| Cache get / put | dict + doubly linked list | O(1) |
| Rate limit | deque per user | O(1) amortized |
| Autocomplete | trie + DFS | O(prefix + nodes visited) |
| Top 10 | heap | O(n log 10) |

## Questions to practice
- Data is lost on restart. How would you add a database?
- With several servers, where do the cache and rate limiter live?
- Idle users stay in the rate limiter. How would you clean them up?
- The server handles one request at a time. What breaks if you add threads?
- Sequential codes are guessable. What would you do instead?
