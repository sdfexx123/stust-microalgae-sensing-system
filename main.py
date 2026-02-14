from web.server import app
from app.config import ensure_dirs

def main():
    ensure_dirs() 
    app.run(host="0.0.0.0", port=5000, debug=True)
    
if __name__ == "__main__":
    main()