import socket
import os
from flask import Flask, render_template
from redis import Redis, RedisError

app = Flask(__name__)

# Lấy cấu hình từ biến môi trường
# Nếu không có biến môi trường, mặc định kết nối tới hostname 'redis-db'
REDIS_HOST = os.getenv('REDIS_HOST', 'redis-db')
REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))

# Kết nối Redis
redis = Redis(host=REDIS_HOST, port=REDIS_PORT, db=0, socket_connect_timeout=2, socket_timeout=2)

@app.route('/')
def index():
    try:
        # Tăng biến đếm 'hits'
        visits = redis.incr('hits')
    except RedisError:
        visits = "Cannot connect to Redis DB!"

    # Lấy Hostname (Container ID) để hiển thị
    hostname = socket.gethostname()
    
    return render_template('index.html', visits=visits, hostname=hostname)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=80)