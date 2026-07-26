import subprocess

def ping_host(host):
    # vulnerable: OS command injection via shell string concatenation
    return subprocess.check_output("ping -c 1 " + host, shell=True)

def lookup(conn, user_id):
    # vulnerable: SQL injection via string concatenation
    return conn.execute("SELECT * FROM users WHERE id='" + user_id + "'").fetchall()
