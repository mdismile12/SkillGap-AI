from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import json
import sqlite3
from datetime import datetime
import os
from ml_engine import MLEngine
from skill_analyzer import SkillAnalyzer
from database import DatabaseManager


app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

# Initialize components
db = DatabaseManager()
ml_engine = MLEngine()
skill_analyzer = SkillAnalyzer(ml_engine)

# Skill names mapping for different domains
SKILL_NAMES = {
    'Python Programming': {
        'S1': 'Logic & Flow Control', 'S2': 'Variables & Data Types',
        'S3': 'Conditional Statements', 'S4': 'Loops & Iteration',
        'S5': 'Functions & Modularity', 'S6': 'Error Handling & Debugging',
        'S7': 'Data Structures', 'S8': 'Algorithms', 'S9': 'OOP',
        'S10': 'File Handling'
    },
    'Web Development': {
        'S1': 'HTML Fundamentals', 'S2': 'CSS Styling & Layout',
        'S3': 'JavaScript Basics', 'S4': 'DOM Manipulation',
        'S5': 'Forms & Validation', 'S6': 'Responsive Design',
        'S7': 'APIs & Fetch', 'S8': 'React/Vue Basics',
        'S9': 'Backend Integration', 'S10': 'Security Best Practices'
    },
    'Data Science': {
        'S1': 'Statistics Fundamentals', 'S2': 'NumPy & Pandas',
        'S3': 'Data Visualization', 'S4': 'Data Cleaning',
        'S5': 'Feature Engineering', 'S6': 'Machine Learning Basics',
        'S7': 'Model Evaluation', 'S8': 'Deep Learning',
        'S9': 'Time Series Analysis', 'S10': 'Big Data & Spark'
    },
    'Cloud & DevOps': {
        'S1': 'Cloud Computing Basics', 'S2': 'AWS Fundamentals',
        'S3': 'Docker & Containers', 'S4': 'Kubernetes Orchestration',
        'S5': 'CI/CD Pipelines', 'S6': 'Infrastructure as Code',
        'S7': 'Monitoring & Logging', 'S8': 'Security & Compliance',
        'S9': 'Network Architecture', 'S10': 'Cost Optimization'
    },
    'Database Design': {
        'S1': 'SQL Fundamentals', 'S2': 'Database Design',
        'S3': 'Normalization', 'S4': 'Complex Queries',
        'S5': 'Indexing & Performance', 'S6': 'Transactions & ACID',
        'S7': 'NoSQL Databases', 'S8': 'Data Modeling',
        'S9': 'Backup & Recovery', 'S10': 'Query Optimization'
    }
}

# YouTube resources mapping
YOUTUBE_RESOURCES = {
    'Python Programming': {
        'S1': 'https://www.youtube.com/results?search_query=python+logic+control+tutorial',
        'S2': 'https://www.youtube.com/results?search_query=python+variables+data+types',
        'S3': 'https://www.youtube.com/results?search_query=python+conditionals+if+else',
        'S4': 'https://www.youtube.com/results?search_query=python+loops+tutorial',
        'S5': 'https://www.youtube.com/results?search_query=python+functions+tutorial',
        'S6': 'https://www.youtube.com/results?search_query=python+debugging+tutorial',
        'S7': 'https://www.youtube.com/results?search_query=python+data+structures',
        'S8': 'https://www.youtube.com/results?search_query=python+algorithms+tutorial',
        'S9': 'https://www.youtube.com/results?search_query=python+object+oriented+programming',
        'S10': 'https://www.youtube.com/results?search_query=python+file+handling'
    },
    'Web Development': {
        'S1': 'https://www.youtube.com/results?search_query=html5+tutorial+fundamentals',
        'S2': 'https://www.youtube.com/results?search_query=css+styling+tutorial',
        'S3': 'https://www.youtube.com/results?search_query=javascript+basics+tutorial',
        'S4': 'https://www.youtube.com/results?search_query=dom+manipulation+javascript',
        'S5': 'https://www.youtube.com/results?search_query=html+forms+validation',
        'S6': 'https://www.youtube.com/results?search_query=responsive+design+tutorial',
        'S7': 'https://www.youtube.com/results?search_query=fetch+api+javascript',
        'S8': 'https://www.youtube.com/results?search_query=react+vue+tutorial',
        'S9': 'https://www.youtube.com/results?search_query=backend+api+integration',
        'S10': 'https://www.youtube.com/results?search_query=web+security+tutorial'
    },
    'Data Science': {
        'S1': 'https://www.youtube.com/results?search_query=statistics+data+science+tutorial',
        'S2': 'https://www.youtube.com/results?search_query=numpy+pandas+tutorial',
        'S3': 'https://www.youtube.com/results?search_query=data+visualization+python',
        'S4': 'https://www.youtube.com/results?search_query=data+cleaning+tutorial',
        'S5': 'https://www.youtube.com/results?search_query=feature+engineering+tutorial',
        'S6': 'https://www.youtube.com/results?search_query=machine+learning+basics',
        'S7': 'https://www.youtube.com/results?search_query=model+evaluation+metrics',
        'S8': 'https://www.youtube.com/results?search_query=deep+learning+neural+networks',
        'S9': 'https://www.youtube.com/results?search_query=time+series+analysis',
        'S10': 'https://www.youtube.com/results?search_query=spark+big+data+tutorial'
    },
    'Cloud & DevOps': {
        'S1': 'https://www.youtube.com/results?search_query=cloud+computing+basics',
        'S2': 'https://www.youtube.com/results?search_query=aws+tutorial+fundamentals',
        'S3': 'https://www.youtube.com/results?search_query=docker+containers+tutorial',
        'S4': 'https://www.youtube.com/results?search_query=kubernetes+tutorial',
        'S5': 'https://www.youtube.com/results?search_query=cicd+pipeline+tutorial',
        'S6': 'https://www.youtube.com/results?search_query=infrastructure+as+code',
        'S7': 'https://www.youtube.com/results?search_query=monitoring+logging+tutorial',
        'S8': 'https://www.youtube.com/results?search_query=cloud+security+tutorial',
        'S9': 'https://www.youtube.com/results?search_query=network+architecture+tutorial',
        'S10': 'https://www.youtube.com/results?search_query=cloud+cost+optimization'
    },
    'Database Design': {
        'S1': 'https://www.youtube.com/results?search_query=sql+tutorial+fundamentals',
        'S2': 'https://www.youtube.com/results?search_query=database+design+tutorial',
        'S3': 'https://www.youtube.com/results?search_query=database+normalization+tutorial',
        'S4': 'https://www.youtube.com/results?search_query=sql+complex+queries+tutorial',
        'S5': 'https://www.youtube.com/results?search_query=database+indexing+tutorial',
        'S6': 'https://www.youtube.com/results?search_query=acid+transactions+tutorial',
        'S7': 'https://www.youtube.com/results?search_query=nosql+databases+tutorial',
        'S8': 'https://www.youtube.com/results?search_query=data+modeling+tutorial',
        'S9': 'https://www.youtube.com/results?search_query=database+backup+recovery',
        'S10': 'https://www.youtube.com/results?search_query=query+optimization+tutorial'
    }
}

def _get_skill_name(domain, skill_code):
    """Get skill name from code and domain"""
    if domain in SKILL_NAMES and skill_code in SKILL_NAMES[domain]:
        return SKILL_NAMES[domain][skill_code]
    return skill_code

def _get_youtube_resource(domain, skill_code):
    """Get YouTube learning resource URL"""
    if domain in YOUTUBE_RESOURCES and skill_code in YOUTUBE_RESOURCES[domain]:
        return YOUTUBE_RESOURCES[domain][skill_code]
    return None

@app.route('/')
def home():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/domains', methods=['GET'])
def get_domains():
    """Get available domains"""
    domains = [
        'Python Programming',
        'Web Development',
        'Data Science',
        'Cloud & DevOps',
        'Database Design'
    ]
    return jsonify({'success': True, 'domains': domains})

@app.route('/api/skills/<domain>', methods=['GET'])
def get_skills_for_domain(domain):
    """Get skills for a specific domain"""
    conn = sqlite3.connect('skill_analyzer.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT DISTINCT skill_tag FROM questions
        WHERE language = ?
        ORDER BY skill_tag
    ''', (domain,))
    
    skills = []
    skill_names = {
        'S1': 'Fundamentals', 'S2': 'Core Concepts', 'S3': 'Advanced Basics',
        'S4': 'Intermediate', 'S5': 'Advanced Features', 'S6': 'Debugging',
        'S7': 'Data Structures', 'S8': 'Algorithms', 'S9': 'Complex Topics',
        'S10': 'Specialized Topics'
    }
    
    for row in cursor.fetchall():
        skills.append({
            'code': row[0],
            'name': skill_names.get(row[0], row[0])
        })
    
    conn.close()
    return jsonify({'success': True, 'skills': skills})

@app.route('/api/questions', methods=['GET'])
def get_questions():
    """Get assessment questions with proper sequencing"""
    try:
        count = int(request.args.get('count', 15))
        domain = request.args.get('domain', 'Python Programming')
        skill_focus = request.args.get('skill_focus', 'all')
        
        conn = sqlite3.connect('skill_analyzer.db')
        cursor = conn.cursor()
        
        # Distribute questions evenly across all skills if 'all'
        if skill_focus == 'all':
            # Get all skills for the domain
            cursor.execute('''
                SELECT DISTINCT skill_tag FROM questions
                WHERE language = ?
                ORDER BY skill_tag
            ''', (domain,))
            
            skills = [row[0] for row in cursor.fetchall()]
            questions_per_skill = max(1, count // len(skills)) if skills else count
            
            questions = []
            for skill in skills:
                cursor.execute('''
                    SELECT question_id, question_text, options, correct_answer, 
                           skill_tag, subskill_tag, difficulty, time_estimate
                    FROM questions 
                    WHERE skill_tag = ? AND language = ?
                    ORDER BY RANDOM() 
                    LIMIT ?
                ''', (skill, domain, questions_per_skill))
                
                for row in cursor.fetchall():
                    questions.append({
                        'question_id': row[0],
                        'question_text': row[1],
                        'options': json.loads(row[2]),
                        'correct_answer': row[3],
                        'skill_tag': row[4],
                        'skill_name' : _get_skill_name(domain, row[4]),
                        'subskill_tag': row[5],
                        'difficulty': row[6],
                        'time_estimate': row[7]
                    })
        else:
            cursor.execute('''
                SELECT question_id, question_text, options, correct_answer, 
                       skill_tag, subskill_tag, difficulty, time_estimate
                FROM questions 
                WHERE skill_tag = ? AND language = ?
                ORDER BY RANDOM() 
                LIMIT ?
            ''', (skill_focus, domain, count))
            
            questions = []
            for row in cursor.fetchall():
                questions.append({
                    'question_id': row[0],
                    'question_text': row[1],
                    'options': json.loads(row[2]),
                    'correct_answer': row[3],
                    'skill_tag': row[4],
                    'skill_name' : _get_skill_name(domain, row[4]),
                    'subskill_tag': row[5],
                    'difficulty': row[6],
                    'time_estimate': row[7]
                })
        
        conn.close()
        
        # Shuffle to avoid gaps
        import random
        random.shuffle(questions)
        
        return jsonify({
            'success': True,
            'count': len(questions),
            'questions': questions
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/submit-assessment', methods=['POST'])
def submit_assessment():
    """Process assessment submission with resource recommendations"""
    try:
        data = request.json
        student_info = data.get('student_info', {})
        responses = data.get('responses', [])
        
        # Validate data
        if not student_info.get('name'):
            return jsonify({'success': False, 'error': 'Name is required'}), 400
        
        if not responses:
            return jsonify({'success': False, 'error': 'No responses provided'}), 400
        
        # Process responses
        processed_responses = []
        for response in responses:
            question_id = response.get('question_id')
            selected_answer = response.get('selected_answer')
            time_taken = response.get('time_taken', 60)
            
            # Get correct answer from database
            conn = sqlite3.connect('skill_analyzer.db')
            cursor = conn.cursor()
            cursor.execute('SELECT correct_answer, skill_tag FROM questions WHERE question_id = ?', (question_id,))
            result = cursor.fetchone()
            conn.close()
            
            if result:
                correct_answer, skill_tag = result
                is_correct = 1 if selected_answer == correct_answer else 0
                
                processed_responses.append({
                    'question_id': question_id,
                    'selected_answer': selected_answer,
                    'is_correct': is_correct,
                    'time_taken': time_taken,
                    'skill_tag': skill_tag,
                    'confidence_level': response.get('confidence_level', 3)
                })
        
        # Save to database
        db_result = db.save_student_response(student_info, processed_responses)
        
        # Analyze performance
        analysis_result = skill_analyzer.analyze_student_performance(
            processed_responses, 
            student_info
        )
        
        # Generate learning path
        learning_path = ml_engine.generate_adaptive_learning_path(
            analysis_result['skill_scores'],
            {
                'learning_style': student_info.get('learning_style', 'Mixed'),
                'pace_factor': student_info.get('pace_factor', 1.0)
            }
        )
        
        # Add YouTube resources to learning path
        domain = student_info.get('domain', 'Python Programming')
        for path_item in learning_path:
            if 'skill' in path_item:
                skill_code = path_item['skill']
                skill_name = _get_skill_name(domain, skill_code)
                path_item['skill_name'] = skill_name
                youtube_url = _get_youtube_resource(domain, skill_code)
                if youtube_url:
                    path_item['youtube_resource'] = youtube_url
                    path_item['resource_title'] = f"Learn {skill_name}"
        
        # Save learning path
        conn = sqlite3.connect('skill_analyzer.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO learning_paths 
            (student_id, session_id, path_data, priority_order, estimated_total_time, resources)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            db_result['student_id'],
            db_result['session_id'],
            json.dumps(learning_path),
            json.dumps([p.get('skill', '') for p in learning_path if 'skill' in p]),
            sum(p.get('estimated_time_hours', 0) for p in learning_path),
            json.dumps([{
                'skill': p.get('skill', ''),
                'youtube_url': p.get('youtube_resource', ''),
                'title': p.get('resource_title', '')
            } for p in learning_path if 'skill' in p and 'youtube_resource' in p])
        ))
        conn.commit()
        conn.close()
        
        # Prepare response
        result = {
            'success': True,
            'session_id': db_result['session_id'],
            'student_id': db_result['student_id'],
            'analysis': analysis_result,
            'learning_path': learning_path,
            'summary': {
                'total_questions': len(responses),
                'correct_answers': sum(r['is_correct'] for r in processed_responses),
                'total_time': sum(r['time_taken'] for r in processed_responses),
                'average_accuracy': (sum(r['is_correct'] for r in processed_responses) / len(processed_responses)) * 100 if processed_responses else 0
            }
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/learning-path/<session_id>', methods=['GET'])
def get_learning_path(session_id):
    """Retrieve learning path by session ID"""
    try:
        conn = sqlite3.connect('skill_analyzer.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT path_data, generated_at 
            FROM learning_paths 
            WHERE session_id = ?
            ORDER BY generated_at DESC 
            LIMIT 1
        ''', (session_id,))
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return jsonify({

                'success': True,
                'path_data': json.loads(result[0]),
                'generated_at': result[1]
            })
        else:
            return jsonify({'success': False, 'error': 'Learning path not found'}), 404
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/student-progress/<student_id>', methods=['GET'])
def get_student_progress(student_id):
    """Get student progress over time"""
    try:
        conn = sqlite3.connect('skill_analyzer.db')
        cursor = conn.cursor()
        

        # Get all sessions for this student
        cursor.execute('''
            SELECT session_id, analyzed_at 
            FROM skill_results 
            WHERE student_id = ? 
            ORDER BY analyzed_at
        ''', (student_id,))
        
        sessions = cursor.fetchall()
        
        # Get skill progress
        skill_progress = {}
        cursor.execute('''
            SELECT skill_tag, score, analyzed_at 
            FROM skill_results 
            WHERE student_id = ? 
            ORDER BY skill_tag, analyzed_at
        ''', (student_id,))
        
        for row in cursor.fetchall():
            skill, score, timestamp = row

            if skill not in skill_progress:
                skill_progress[skill] = []
            skill_progress[skill].append({
                'score': score,
                'timestamp': timestamp
            })
        
        conn.close()
        
        return jsonify({
            'success': True,
            'sessions': [{'session_id': s[0], 'analyzed_at': s[1]} for s in sessions],
            'skill_progress': skill_progress
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/compare-peers', 

methods=['POST'])
def compare_with_peers():
    """Compare student performance with peers"""
    try:
        data = request.json
        student_scores = data.get('scores', {})
        
        # Get peer averages from database
        conn = sqlite3.connect('skill_analyzer.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT skill_tag, AVG(score) as avg_score
            FROM skill_results 
            GROUP BY skill_tag
        ''')
        
        peer_averages = {row[0]: row[1] for 

row in cursor.fetchall()}
        conn.close()
        
        # Compare
        comparison = {}
        for skill, student_score in student_scores.items():
            if isinstance(student_score, dict):
                student_val = student_score.get('final_score', 0)
            else:
                student_val = student_score
            
            peer_avg = peer_averages.get(skill, 50)
            
            if student_val > peer_avg + 10:
                status = 'Above Average'
            elif student_val < peer_avg - 10:
                status = 'Below Average'
            else:

                status = 'Average'
            
            comparison[skill] = {
                'student_score': student_val,
                'peer_average': peer_avg,
                'difference': student_val - peer_avg,
                'status': status
            }
        
        return jsonify({
            'success': True,
            'comparison': comparison,
            'overall_peer_average': sum(peer_averages.values()) / len(peer_averages) if peer_averages else 50
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': 

str(e)}), 500

@app.route('/api/adaptive-questions', methods=['POST'])
def get_adaptive_questions():
    """Get adaptive questions based on performance"""
    try:
        data = request.json
        student_id = data.get('student_id')
        skill_tag = data.get('skill_tag', 'all')
        
        # Get student performance for this skill
        conn = sqlite3.connect('skill_analyzer.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT is_correct, time_taken 
            FROM responses r

            JOIN questions q ON r.question_id = q.question_id
            WHERE r.student_id = ? AND q.skill_tag = ?
            ORDER BY r.response_id DESC 
            LIMIT 10
        ''', (student_id, skill_tag))
        
        history = []
        for row in cursor.fetchall():
            history.append({
                'accuracy': row[0],
                'time': row[1]
            })
        
        # Use ML engine to predict next questions
        prediction = ml_engine.predict_next_questions(student_id, skill_tag, history)
        

        # Get questions based on prediction
        difficulty = prediction['difficulty']
        count = prediction['count']
        
        cursor.execute('''
            SELECT question_id, question_text, options, correct_answer, 
                   skill_tag, difficulty, time_estimate
            FROM questions 
            WHERE skill_tag = ? AND difficulty BETWEEN ?-1 AND ?+1
            ORDER BY RANDOM()
            LIMIT ?
        ''', (skill_tag, difficulty, difficulty, count))
        
        questions = []
        for row in cursor.fetchall():
            questions.append({
                'question_id': row[0],
                'question_text': row[1],

                'options': json.loads(row[2]),
                'correct_answer': row[3],
                'skill_tag': row[4],
                'difficulty': row[5],
                'time_estimate': row[6],
                'adaptive_reason': f"Based on your previous performance: accuracy {prediction}"
            })
        
        conn.close()
        
        return jsonify({
            'success': True,
            'adaptive': True,
            'difficulty_level': difficulty,
            'prediction_reason': prediction,
            'questions': questions
        })
        
    except Exception as e:

        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('data', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    # Generate dataset if not exists
    if not os.path.exists('data/questions.json'):
        print("📊 Generating dataset...")
        from dataset_generator import DatasetGenerator
        generator = DatasetGenerator()
        generator.generate_question_dataset(500)
        generator.generate_student_performance_data(1000)
    

    # Start the application
    print("🚀 Starting AI Skill Gap Analyzer...")
    print("🌐 Access at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)