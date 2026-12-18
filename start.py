"""One isolated, disposable MySQL instance per free demo container."""
import os
import secrets
import subprocess
import tempfile
import time
import mysql.connector
import uvicorn
from main import app

folder = tempfile.mkdtemp()
args = ["mysqld", "--no-defaults", "--datadir="+folder, "--socket="+folder+"/mysql.sock",
        "--pid-file="+folder+"/mysql.pid", "--skip-log-bin", "--mysqlx=OFF",
        "--bind-address=127.0.0.1", "--innodb-buffer-pool-size=32M",
        "--performance-schema=OFF", "--max-connections=12", "--secure-file-priv=NULL"]
subprocess.run(args+["--initialize-insecure"], check=True)
server = subprocess.Popen(args)
try:
    for attempt in range(60):
        try:
            db = mysql.connector.connect(unix_socket=folder+"/mysql.sock", user="root")
            break
        except mysql.connector.Error:
            if server.poll() is not None or attempt == 59:
                raise
            time.sleep(1)
    name = app.title.lower()
    pw = secrets.token_hex(24)
    with db.cursor() as cur:
        cur.execute(f"CREATE DATABASE {name}")
        cur.execute(f"CREATE USER 'demo'@'127.0.0.1' IDENTIFIED BY '{pw}'")
        cur.execute(f"GRANT CREATE, SELECT, INSERT ON {name}.* TO 'demo'@'127.0.0.1'")
        cur.execute("ALTER USER 'root'@'localhost' ACCOUNT LOCK")
    db.close()
    os.environ.update(DB_USER="demo", DB_PASSWORD=pw)
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT","7860")), limit_concurrency=10)
finally:
    server.terminate()
    server.wait()
