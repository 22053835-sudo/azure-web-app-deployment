import os
import sqlite3
from pathlib import Path
from contextlib import closing
from flask import Flask, render_template, jsonify, request

def create_app(config=None):
    app = Flask(__name__)
    app.config.update(DATABASE=os.getenv('LOCAL_DATABASE', str(Path(__file__).with_name('app.db'))))
    if config:
        app.config.update(config)
    def connect():
        return sqlite3.connect(app.config['DATABASE'])
    with closing(connect()) as db:
        db.execute('CREATE TABLE IF NOT EXISTS deployments (id INTEGER PRIMARY KEY, name TEXT NOT NULL, environment TEXT NOT NULL)')
        db.commit()
    @app.get('/')
    def home():
        with closing(connect()) as db:
            rows = db.execute('SELECT id,name,environment FROM deployments ORDER BY id DESC').fetchall()
        return render_template('index.html', rows=rows, sql_configured=bool(os.getenv('AZURE_SQL_CONNECTION_STRING')), blob_configured=bool(os.getenv('AZURE_STORAGE_ACCOUNT_URL')))
    @app.get('/health')
    def health():
        try:
            with closing(connect()) as db:
                db.execute('SELECT 1').fetchone()
            return jsonify(status='ok', database='sqlite')
        except sqlite3.Error:
            return jsonify(status='unavailable'), 503
    @app.get('/api/deployments')
    def deployments():
        with closing(connect()) as db:
            rows = db.execute('SELECT id,name,environment FROM deployments ORDER BY id DESC').fetchall()
        return jsonify([dict(id=r[0],name=r[1],environment=r[2]) for r in rows])
    @app.post('/api/deployments')
    def add():
        data = request.get_json(silent=True)
        if not isinstance(data,dict):
            return jsonify(error='JSON object required'),400
        name, env = data.get('name'), data.get('environment')
        if not isinstance(name,str) or not 1 <= len(name.strip()) <= 80 or env not in ('development','staging','production'):
            return jsonify(error='Valid name and environment required'),400
        with closing(connect()) as db:
            cursor=db.execute('INSERT INTO deployments(name,environment) VALUES (?,?)',(name.strip(),env))
            db.commit()
            return jsonify(id=cursor.lastrowid),201
    return app
