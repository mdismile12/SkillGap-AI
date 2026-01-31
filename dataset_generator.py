import json
import random
from faker import Faker
import pandas as pd
from datetime import datetime, timedelta

class DatasetGenerator:
    def __init__(self):
        self.fake = Faker()
        
        # Multi-domain skill definitions
        self.domains = {
            'Python Programming': {
                'skills': {
                    'S1': 'Logic & Flow Control',
                    'S2': 'Variables & Data Types',
                    'S3': 'Conditional Statements',
                    'S4': 'Loops & Iteration',
                    'S5': 'Functions & Modularity',
                    'S6': 'Error Handling & Debugging',
                    'S7': 'Data Structures',
                    'S8': 'Algorithms',
                    'S9': 'Object-Oriented Programming',
                    'S10': 'File Handling'
                }
            },
            'Web Development': {
                'skills': {
                    'S1': 'HTML Fundamentals',
                    'S2': 'CSS Styling & Layout',
                    'S3': 'JavaScript Basics',
                    'S4': 'DOM Manipulation',
                    'S5': 'Forms & Validation',
                    'S6': 'Responsive Design',
                    'S7': 'APIs & Fetch',
                    'S8': 'React/Vue Basics',
                    'S9': 'Backend Integration',
                    'S10': 'Security Best Practices'
                }
            },
            'Data Science': {
                'skills': {
                    'S1': 'Statistics Fundamentals',
                    'S2': 'NumPy & Pandas',
                    'S3': 'Data Visualization',
                    'S4': 'Data Cleaning',
                    'S5': 'Feature Engineering',
                    'S6': 'Machine Learning Basics',
                    'S7': 'Model Evaluation',
                    'S8': 'Deep Learning',
                    'S9': 'Time Series Analysis',
                    'S10': 'Big Data & Spark'
                }
            },
            'Cloud & DevOps': {
                'skills': {
                    'S1': 'Cloud Computing Basics',
                    'S2': 'AWS Fundamentals',
                    'S3': 'Docker & Containers',
                    'S4': 'Kubernetes Orchestration',
                    'S5': 'CI/CD Pipelines',
                    'S6': 'Infrastructure as Code',
                    'S7': 'Monitoring & Logging',
                    'S8': 'Security & Compliance',
                    'S9': 'Network Architecture',
                    'S10': 'Cost Optimization'
                }
            },
            'Database Design': {
                'skills': {
                    'S1': 'SQL Fundamentals',
                    'S2': 'Database Design',
                    'S3': 'Normalization',
                    'S4': 'Complex Queries',
                    'S5': 'Indexing & Performance',
                    'S6': 'Transactions & ACID',
                    'S7': 'NoSQL Databases',
                    'S8': 'Data Modeling',
                    'S9': 'Backup & Recovery',
                    'S10': 'Query Optimization'
                }
            }
        }
        
        self.subskills = {
            'S1': ['S1.1', 'S1.2', 'S1.3'],
            'S2': ['S2.1', 'S2.2', 'S2.3'],
            'S3': ['S3.1', 'S3.2'],
            'S4': ['S4.1', 'S4.2', 'S4.3'],
            'S5': ['S5.1', 'S5.2'],
            'S6': ['S6.1', 'S6.2'],
            'S7': ['S7.1', 'S7.2', 'S7.3'],
            'S8': ['S8.1', 'S8.2'],
            'S9': ['S9.1', 'S9.2', 'S9.3'],
            'S10': ['S10.1']
        }
        
        self.youtube_resources = {
            'Python Programming': {
                'S1': 'https://youtu.be/watch?v=logic-flow',
                'S2': 'https://youtu.be/watch?v=python-variables',
                'S3': 'https://youtu.be/watch?v=python-conditionals',
                'S4': 'https://youtu.be/watch?v=python-loops',
                'S5': 'https://youtu.be/watch?v=python-functions',
                'S6': 'https://youtu.be/watch?v=python-debugging',
                'S7': 'https://youtu.be/watch?v=python-datastructures',
                'S8': 'https://youtu.be/watch?v=python-algorithms',
                'S9': 'https://youtu.be/watch?v=python-oop',
                'S10': 'https://youtu.be/watch?v=python-files'
            },
            'Web Development': {
                'S1': 'https://youtu.be/watch?v=html-basics',
                'S2': 'https://youtu.be/watch?v=css-styling',
                'S3': 'https://youtu.be/watch?v=javascript-basics',
                'S4': 'https://youtu.be/watch?v=dom-manipulation',
                'S5': 'https://youtu.be/watch?v=forms-validation',
                'S6': 'https://youtu.be/watch?v=responsive-design',
                'S7': 'https://youtu.be/watch?v=apis-fetch',
                'S8': 'https://youtu.be/watch?v=react-basics',
                'S9': 'https://youtu.be/watch?v=backend-integration',
                'S10': 'https://youtu.be/watch?v=web-security'
            },
            'Data Science': {
                'S1': 'https://youtu.be/watch?v=statistics',
                'S2': 'https://youtu.be/watch?v=pandas-numpy',
                'S3': 'https://youtu.be/watch?v=data-visualization',
                'S4': 'https://youtu.be/watch?v=data-cleaning',
                'S5': 'https://youtu.be/watch?v=feature-engineering',
                'S6': 'https://youtu.be/watch?v=ml-basics',
                'S7': 'https://youtu.be/watch?v=model-evaluation',
                'S8': 'https://youtu.be/watch?v=deep-learning',
                'S9': 'https://youtu.be/watch?v=timeseries',
                'S10': 'https://youtu.be/watch?v=spark-big-data'
            },
            'Cloud & DevOps': {
                'S1': 'https://youtu.be/watch?v=cloud-basics',
                'S2': 'https://youtu.be/watch?v=aws-fundamentals',
                'S3': 'https://youtu.be/watch?v=docker-containers',
                'S4': 'https://youtu.be/watch?v=kubernetes',
                'S5': 'https://youtu.be/watch?v=cicd-pipelines',
                'S6': 'https://youtu.be/watch?v=iac',
                'S7': 'https://youtu.be/watch?v=monitoring',
                'S8': 'https://youtu.be/watch?v=security',
                'S9': 'https://youtu.be/watch?v=networking',
                'S10': 'https://youtu.be/watch?v=cost-optimization'
            },
            'Database Design': {
                'S1': 'https://youtu.be/watch?v=sql-fundamentals',
                'S2': 'https://youtu.be/watch?v=db-design',
                'S3': 'https://youtu.be/watch?v=normalization',
                'S4': 'https://youtu.be/watch?v=complex-queries',
                'S5': 'https://youtu.be/watch?v=indexing',
                'S6': 'https://youtu.be/watch?v=acid-transactions',
                'S7': 'https://youtu.be/watch?v=nosql',
                'S8': 'https://youtu.be/watch?v=data-modeling',
                'S9': 'https://youtu.be/watch?v=backup-recovery',
                'S10': 'https://youtu.be/watch?v=query-optimization'
            }
        }
    
    def generate_question(self, question_id, skill_tag):
        """Generate a single programming question"""
        question_types = [
            self._generate_mcq_question,
            self._generate_code_output_question,
            self._generate_logic_question,
            self._generate_bug_finding_question
        ]
        
        generator = random.choice(question_types)
        return generator(question_id, skill_tag)
    
    def _generate_mcq_question(self, q_id, 

skill_tag):
        """Generate MCQ question"""
        base_questions = {
            'S1': [
                "What is the output of the following code: print(5 + 3 * 2)?",
                "Which operator has the highest precedence in Python?",
                "What will be the value of x after: x = 10; x += 5; x *= 2?"
            ],
            'S2': [
                "Which of these is a mutable data type in Python?",
                "What is the data type of: type(3.14)",
                "How do you create a tuple with one element?"
            ],
            'S3': [
                "What will this code print: if 5 > 3: print('Yes') else: print('No')",
                "How do you write an 'elif' statement?",
                "What's the difference between '==' and 'is' operator?"
            ]
        }
        
        question_text = random.choice(base_questions.get(skill_tag, ["What is Python?"]))
        
        if "output" in question_text.lower():
            options = self._generate_output_options()
            correct = random.choice(options)
        elif "mutable" in question_text.lower():
            options = ["list", "string", "int", "tuple"]
            correct = "list"
        elif "data type" in question_text.lower():
            options = ["int", "float", "string", 

"bool"]
            correct = "float"
        else:
            options = [f"Option {chr(65+i)}" for i in range(4)]
            correct = random.choice(options)
        
        return {
            'question_id': q_id,
            'question_text': question_text,
            'question_type': 'MCQ',
            'options': options,
            'correct_answer': correct,
            'explanation': f"This question tests your understanding of {self.skills[skill_tag]}",
            'skill_tag': skill_tag,
            'subskill_tag': random.choice(self.subskills[skill_tag]),
            'difficulty': random.randint(1, 5),
            'time_estimate': random.randint(30, 

120)
        }
    
    def _generate_code_output_question(self, q_id, skill_tag):
        """Generate code output prediction question"""
        code_snippets = {
            'S4': '''for i in range(3):
    print(i * 2)''',
            'S5': '''def multiply(a, b=2):
    return a * b
print(multiply(3))''',
            'S6': '''try:
    x = 10 / 0
except ZeroDivisionError:
    print("Error handled")
finally:
    print("Cleanup")'''
        }

        
        snippet = code_snippets.get(skill_tag, "print('Hello')")
        question_text = f"What is the output of the following code?\n\n{snippet}"
        
        # Generate plausible outputs
        outputs = {
            'S4': ['0\n2\n4', '0\n1\n2', '2\n4\n6', '0\n2\n4\n6'],
            'S5': ['6', '3', 'Error', 'None'],
            'S6': ['Error handled\nCleanup', 'Cleanup', 'Error', '10']
        }
        
        options = outputs.get(skill_tag, ['Option A', 'Option B', 'Option C', 'Option D'])
        correct = options[0] if options else "No output"
        
        return {

            'question_id': q_id,
            'question_text': question_text,
            'question_type': 'Code',
            'options': options,
            'correct_answer': correct,
            'explanation': "Trace the code execution step by step to find the output",
            'skill_tag': skill_tag,
            'subskill_tag': random.choice(self.subskills[skill_tag]),
            'difficulty': random.randint(2, 4),
            'time_estimate': 90
        }
    
    def _generate_logic_question(self, q_id, skill_tag):
        """Generate logic-based question"""
        logic_questions = [
            "Which loop would you use when you know the exact number of iterations?",
            "What's the time complexity of searching in a list?",
            "When would you use a dictionary instead of a list?"
        ]
        
        return {
            'question_id': q_id,
            'question_text': random.choice(logic_questions),
            'question_type': 'Logic',
            'options': ['Option A', 'Option B', 'Option C', 'Option D'],
            'correct_answer': 'Option B',
            'explanation': "This tests your logical reasoning about programming concepts",
            'skill_tag': skill_tag,
            'subskill_tag': random.choice(self.subskills[skill_tag]),
            'difficulty': random.randint(3, 5),
            'time_estimate': 60
        }

    
    def _generate_bug_finding_question(self, q_id, skill_tag):
        """Generate bug finding question"""
        buggy_code = '''def calculate_average(numbers):
    total = 0
    for num in numbers:
        total = total + num
    average = total / len(numbers)
    return average
    
# What's wrong with this function?'''
        
        return {
            'question_id': q_id,
            'question_text': f"Find the bug in this code:\n\n{buggy_code}",
            'question_type': 'Code',
            'options': [

                "Nothing wrong",
                "No return statement",
                "Division by zero possible",
                "Variable not defined"
            ],
            'correct_answer': "Division by zero possible",
            'explanation': "If numbers list is empty, len(numbers) will be 0 causing division by zero",
            'skill_tag': skill_tag,
            'subskill_tag': random.choice(self.subskills[skill_tag]),
            'difficulty': 4,
            'time_estimate': 120
        }
    
    def _generate_output_options(self):
        """Generate plausible output options for MCQ"""
        base_outputs = ['10', '14', '16', '20', 

'Error', 'None', 'True', 'False']
        return random.sample(base_outputs, 4)
    
    def generate_question_dataset(self, num_questions=500):
        """Generate a large dataset of questions"""
        questions = []
        
        for i in range(1, num_questions + 1):
            skill = random.choice(list(self.skills.keys()))
            question = self.generate_question(i, skill)
            questions.append(question)
        
        # Save to JSON file
        with open('data/questions.json', 'w') as f:
            json.dump(questions, f, indent=2)

        
        print(f"✅ Generated {num_questions} questions in data/questions.json")
        return questions
    
    def generate_student_performance_data(self, num_students=1000):
        """Generate synthetic student performance data for ML training"""
        student_data = []
        
        for i in range(num_students):
            student = {
                'student_id': i + 1,
                'education_level': random.choice(['High School', 'Undergraduate', 'Graduate', 'Professional']),
                'programming_experience': random.randint(0, 5),  # years
                'hours_per_week': 

random.randint(2, 20),
                'preferred_learning_style': random.choice(['Visual', 'Textual', 'Hands-on', 'Mixed']),
                'age': random.randint(18, 35),
                'background': random.choice(['CS', 'Engineering', 'Science', 'Arts', 'Business'])
            }
            
            # Generate performance for each skill
            for skill in self.skills.keys():
                # Base score influenced by experience and education
                base_score = (
                    student['programming_experience'] * 5 +
                    (3 if student['education_level'] in ['Graduate', 'Professional'] else 0) +
                    random.randint(-10, 10)

                )
                base_score = max(0, min(100, base_score))
                
                student[f'{skill}_score'] = base_score
                student[f'{skill}_time'] = random.randint(30, 300)  # seconds per question
                student[f'{skill}_attempts'] = random.randint(1, 5)
            
            student_data.append(student)
        
        df = pd.DataFrame(student_data)
        df.to_csv('data/student_performance.csv', index=False)
        print(f"✅ Generated {num_students} student records in data/student_performance.csv")
        return df


# Generate datasets
if __name__ == "__main__":
    generator = DatasetGenerator()
    generator.generate_question_dataset(500)
    generator.generate_student_performance_data(1000)