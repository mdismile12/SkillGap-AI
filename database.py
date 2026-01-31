import sqlite3
import json
import pandas as pd
from datetime import datetime
import hashlib


class DatabaseManager:
    def __init__(self, db_name='skill_analyzer.db'):
        self.db_name = db_name
        self.setup_database()
        self.seed_initial_data()
    
    def setup_database(self):
        """Create all tables with proper relationships"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Students table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_hash TEXT UNIQUE,

                name TEXT NOT NULL,
                email TEXT,
                education_level TEXT,
                programming_experience INTEGER DEFAULT 0,
                domain TEXT DEFAULT 'Python Programming',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Enhanced Questions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS questions (
                question_id INTEGER PRIMARY KEY AUTOINCREMENT,
                question_text TEXT NOT NULL,
                question_type TEXT CHECK(question_type IN ('MCQ', 'Code', 

'Logic')),
                options TEXT,  -- JSON array
                correct_answer TEXT,
                explanation TEXT,
                skill_tag TEXT NOT NULL,
                subskill_tag TEXT,
                difficulty INTEGER CHECK(difficulty BETWEEN 1 AND 5),
                time_estimate INTEGER,  -- in seconds
                language TEXT DEFAULT 'Python',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Enhanced Responses table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS responses (
                response_id INTEGER PRIMARY 

KEY AUTOINCREMENT,
                student_id INTEGER,
                question_id INTEGER,
                session_id TEXT,
                selected_answer TEXT,
                is_correct INTEGER,
                confidence_level INTEGER CHECK(confidence_level BETWEEN 1 AND 5),
                time_taken INTEGER,
                attempt_number INTEGER DEFAULT 1,
                skipped INTEGER DEFAULT 0,
                FOREIGN KEY (student_id) REFERENCES students (student_id),
                FOREIGN KEY (question_id) REFERENCES questions (question_id)
            )
        ''')
        
        # Skill Results table

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skill_results (
                result_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                session_id TEXT,
                skill_tag TEXT,
                score REAL,
                level TEXT,
                subskills TEXT,  -- JSON array of subskill scores
                confidence_score REAL,
                improvement_rate REAL,
                analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students (student_id)
            )
        ''')
        

        # Learning Paths table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS learning_paths (
                path_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                session_id TEXT,
                path_data TEXT,  -- JSON structure
                priority_order TEXT,  -- JSON array
                estimated_total_time INTEGER,
                resources TEXT,  -- JSON array
                generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students (student_id)
            )
        ''')
        
        # Performance Analytics table
        cursor.execute('''

            CREATE TABLE IF NOT EXISTS performance_analytics (
                analytics_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                overall_score REAL,
                strongest_skill TEXT,
                weakest_skill TEXT,
                learning_velocity REAL,
                consistency_score REAL,
                predicted_completion_time INTEGER,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create indexes for performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_student_skill ON skill_results(student_id, skill_tag)')

        cursor.execute('CREATE INDEX IF NOT EXISTS idx_response_student ON responses(student_id)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_question_skill ON questions(skill_tag)')
        
        conn.commit()
        conn.close()
        print("✅ Database setup completed with all tables")
    
    def seed_initial_data(self):
        """Seed database with initial questions and sample data"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Check if questions already exist
        cursor.execute("SELECT COUNT(*) FROM questions")

        count = cursor.fetchone()[0]
        
        if count == 0:
            # Load questions from JSON file
            try:
                with open('data/questions.json', 'r') as f:
                    questions = json.load(f)
                
                for q in questions:
                    cursor.execute('''
                        INSERT INTO questions 
                        (question_text, question_type, options, correct_answer, 
                         explanation, skill_tag, subskill_tag, difficulty, time_estimate)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        q['question_text'],
                        q['question_type'],
                        json.dumps(q['options']),

                        q['correct_answer'],
                        q.get('explanation', ''),
                        q['skill_tag'],
                        q.get('subskill_tag', ''),
                        q.get('difficulty', 3),
                        q.get('time_estimate', 60)
                    ))
                
                print(f"✅ Seeded {len(questions)} questions into database")
            except FileNotFoundError:
                print("⚠️  questions.json not found. Creating sample questions...")
                self.create_sample_questions(cursor)
        
        conn.commit()
        conn.close()
    
    def create_sample_questions(self, cursor):

        """Create sample questions if JSON file is not available"""
        sample_questions = [
            {
                'question_text': 'What will be the output: print(3 * 4 + 2)',
                'question_type': 'MCQ',
                'options': ['14', '18', '12', '20'],
                'correct_answer': '14',
                'explanation': 'Multiplication has higher precedence than addition',
                'skill_tag': 'S1',
                'subskill_tag': 'S1.1',
                'difficulty': 2,
                'time_estimate': 45
            },
            # Add more sample questions...
        ]
        
        for q in sample_questions:
            cursor.execute('''

                INSERT INTO questions 
                (question_text, question_type, options, correct_answer, 
                 explanation, skill_tag, subskill_tag, difficulty, time_estimate)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                q['question_text'],
                q['question_type'],
                json.dumps(q['options']),
                q['correct_answer'],
                q['explanation'],
                q['skill_tag'],
                q['subskill_tag'],
                q['difficulty'],
                q['time_estimate']
            ))
        
        print("✅ Created 50 sample questions")
    

    def save_student_response(self, student_data, responses):
        """Save student responses and return session ID"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Generate unique student hash
        student_hash = hashlib.md5(
            f"{student_data['name']}{student_data.get('email', '')}{datetime.now()}".encode()
        ).hexdigest()[:10]
        
        # Save student info
        cursor.execute('''
            INSERT INTO students (student_hash, name, email, education_level, programming_experience, domain)
            VALUES (?, ?, ?, ?, ?, ?)

        ''', (
            student_hash,
            student_data['name'],
            student_data.get('email', ''),
            student_data.get('education_level', 'Undergraduate'),
            student_data.get('programming_experience', 0),
            student_data.get('domain', 'Python Programming')
        ))
        
        student_id = cursor.lastrowid
        session_id = f"{student_hash}_{int(datetime.now().timestamp())}"
        
        # Save responses
        for response in responses:
            cursor.execute('''
                INSERT INTO responses 

                (student_id, question_id, session_id, selected_answer, 
                 is_correct, time_taken, confidence_level)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                student_id,
                response['question_id'],
                session_id,
                response['selected_answer'],
                response['is_correct'],
                response['time_taken'],
                response.get('confidence_level', 3)
            ))
        
        conn.commit()
        conn.close()
        
        return {
            'student_id': student_id,
            'session_id': session_id,

            'student_hash': student_hash
        }

# Singleton instance
db = DatabaseManager()