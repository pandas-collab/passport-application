#!/bin/bash
export FLASK_APP=app.py
export FLASK_ENV=development
python3 -m pip install -r requirements.txt
python3 -c "from app import init_db; init_db(); print('Database initialized')"
python3 app.py
