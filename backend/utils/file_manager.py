import os
import shutil
import uuid
from pathlib import Path
from datetime import datetime
import threading

class FileManager:
    def __init__(self, base_temp_dir):
        self.base_temp_dir = Path(base_temp_dir)
        self.base_temp_dir.mkdir(exist_ok=True)
    
    def create_session_dir(self):
        """Create a unique session directory"""
        session_id = str(uuid.uuid4())
        session_dir = self.base_temp_dir / session_id
        session_dir.mkdir(exist_ok=True)
        return session_id, session_dir
    
    def get_session_dir(self, session_id):
        """Get session directory path"""
        return self.base_temp_dir / session_id
    
    def save_upload(self, file, session_id, filename="template.pdf"):
        """Save uploaded file to session directory"""
        session_dir = self.get_session_dir(session_id)
        filepath = session_dir / filename
        file.save(str(filepath))
        return filepath
    
    def cleanup_session(self, session_id, delay=0):
        """Delete session directory after optional delay"""
        def delete():
            try:
                session_dir = self.get_session_dir(session_id)
                if session_dir.exists():
                    shutil.rmtree(session_dir)
                    print(f"[{datetime.now()}] Cleaned up session: {session_id}")
            except Exception as e:
                print(f"Error cleaning up session {session_id}: {e}")
        
        if delay > 0:
            timer = threading.Timer(delay, delete)
            timer.daemon = True
            timer.start()
        else:
            delete()
    
    def get_file_path(self, session_id, filename):
        """Get full path to a file in session directory"""
        return self.get_session_dir(session_id) / filename
    
    def cleanup_old_sessions(self, max_age_hours=24):
        """Clean up sessions older than max_age_hours"""
        now = datetime.now().timestamp()
        for session_dir in self.base_temp_dir.iterdir():
            if session_dir.is_dir():
                age_hours = (now - session_dir.stat().st_mtime) / 3600
                if age_hours > max_age_hours:
                    shutil.rmtree(session_dir)
                    print(f"Cleaned up old session: {session_dir.name}")
