import random

codes = [200, 404, 500, 403]
methods = ["GET", "POST", "PUT", "DELETE"]

with open("logs/server.log", "w") as f:
    for i in range(50000):
        f.write(
            f"2026-01-21 10:{i%60:02d}:{i%60:02d} "
            f"192.168.1.{random.randint(1,255)} "
            f"{random.choice(methods)} "
            f"{random.choice(codes)}\n"
        )
