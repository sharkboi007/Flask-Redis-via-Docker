from flask import Flask
import redis
import os

app = Flask(__name__)

# Redis connection using service name (important concept)
redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = 6379

cache = redis.Redis(host=redis_host, port=redis_port)

@app.route("/")
def home():
    try:
        visits = cache.incr("counter")
        return f"Hello! You have visited {visits} times.\n"
    except Exception as e:
        return f"Redis connection failed: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)