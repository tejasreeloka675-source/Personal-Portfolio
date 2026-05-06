#!/usr/bin/env python3
"""
Alternative Python server for serving the portfolio website.
Useful if Node.js is not installed.
This serves static files only (no API functionality).

Usage: python python_server.py
Then open: http://localhost:3000
"""

import http.server
import socketserver
import os
import json
from pathlib import Path

PORT = 3000
PUBLIC_DIR = os.path.join(os.path.dirname(__file__), 'public')

class PortfolioHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PUBLIC_DIR, **kwargs)

    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Cache-Control', 'no-store, max-age=0')
        super().end_headers()

    def do_GET(self):
        # API endpoints simulation
        if self.path == '/api/profile':
            profile = {
                "name": "Tejasree",
                "role": "B.Tech Student (Artificial Intelligence and Machine Learning)",
                "about": "I am a B.Tech student specializing in Artificial Intelligence and Machine Learning at Aurora University. I have a strong interest in web development and enjoy building practical applications. I am a quick learner and eager to gain real-world experience through internships.",
                "education": {
                    "degree": "B.Tech",
                    "specialization": "Artificial Intelligence and Machine Learning",
                    "institution": "Aurora University"
                },
                "techSkills": [
                    "Python",
                    "SQL",
                    "MySQL",
                    "Data Structures",
                    "HTML & CSS",
                    "JavaScript",
                    "Web Development"
                ],
                "softSkills": [
                    "Teamwork",
                    "Time Management",
                    "Leadership",
                    "Effective Communication",
                    "Critical Thinking",
                    "Problem-Solving",
                    "Quick Learner"
                ]
            }
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(profile).encode())
            return

        if self.path == '/api/projects':
            projects = [
                {
                    "id": 1,
                    "title": "Learning Management System (LMS)",
                    "technologies": "SQL, DBMS",
                    "description": "Developed a database-driven LMS to manage courses, student records, and assessments with efficient data storage and retrieval."
                },
                {
                    "id": 2,
                    "title": "Uncertainty-Aware Decision Support System",
                    "technologies": "Python, AI Concepts",
                    "description": "Built a decision support system to handle uncertain data and improve decision-making using basic AI techniques."
                },
                {
                    "id": 3,
                    "title": "Deadlock Prevention in Airline Reservation System",
                    "technologies": "C, Operating Systems",
                    "description": "Implemented deadlock prevention techniques to manage resource allocation and ensure safe execution in an airline reservation system."
                },
                {
                    "id": 4,
                    "title": "Campus Placement Recruitment System",
                    "technologies": "Web Development, SQL",
                    "description": "Created a recruitment workflow system to streamline placement data management and student-company coordination."
                }
            ]
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(projects).encode())
            return

        # Serve static files
        super().do_GET()

    def log_message(self, format, *args):
        """Custom logging"""
        print(f"[{self.log_date_time_string()}] {format % args}")


if __name__ == '__main__':
    os.chdir(PUBLIC_DIR)
    
    handler = PortfolioHandler
    
    try:
        with socketserver.TCPServer(("", PORT), handler) as httpd:
            print(f"\n{'='*60}")
            print(f"🚀 Portfolio Server Running!")
            print(f"{'='*60}")
            print(f"📍 Open your browser and go to:")
            print(f"   http://localhost:{PORT}")
            print(f"\n💡 Press Ctrl+C to stop the server")
            print(f"{'='*60}\n")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✋ Server stopped!")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"\n❌ Port {PORT} is already in use!")
            print(f"   Either close the other process or use a different port.")
        else:
            print(f"\n❌ Error: {e}")
