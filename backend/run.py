
from app import create_app

app = create_app()

if __name__ == "__main__": 
    # This condition is True only when you run the file with python run.py. 
    # If another file imports something from run.py, the condition is False and the server doesn't start.
    app.run(host="0.0.0.0", port=5000)
    # Since your Ubuntu Server is a VM, you need this host to access the server from outside the VM.