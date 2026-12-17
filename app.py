# Intentionally vulnerable sample for security-scanner testing. Do not deploy.
import subprocess
from flask import Flask, request

app = Flask(__name__)

@app.route("/run")
def run(): return subprocess.check_output(request.args.get("cmd"), shell=True)

@app.route("/read")
def read(): return open(request.args.get("path")).read()

if __name__ == "__main__": app.run(debug=True)
  
