from app.init import create_app
import os


os.makedirs("notes", exist_ok=True)

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
