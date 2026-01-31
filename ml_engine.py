import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import joblib
from datetime import datetime
import json

class MLEngine:
    def __init__(self):
        self.skill_clf = None
        self.difficulty_predictor = None
        self.student_cluster_model = None
        self.scaler = StandardScaler()
        self.pca = PCA(n_components=3)
        
        # Skill dependencies graph
        self.skill_dependencies = {
            'S1': [],  # Logic & Flow
            'S2': ['S1'],  # Variables
            'S3': ['S1', 'S2'],  # Conditionals
            'S4': ['S1', 'S3'],  # Loops
            'S5': ['S1', 'S2', 'S4'],  # Functions

            'S6': ['S1', 'S3', 'S4', 'S5'],  # Debugging
            'S7': ['S2', 'S4'],  # Data Structures
            'S8': ['S1', 'S4', 'S7'],  # Algorithms
            'S9': ['S2', 'S5', 'S7'],  # OOP
            'S10': ['S5', 'S7']  # File Handling
        }
        
    def train_skill_classifier(self, X_train, y_train):
        """Train classifier to predict skill mastery"""
        self.skill_clf = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            class_weight='balanced'
        )
        self.skill_clf.fit(X_train, y_train)
        joblib.dump(self.skill_clf, 'models/skill_classifier.pkl')

        return self.skill_clf
    
    def predict_skill_mastery(self, student_features):
        """Predict skill mastery level"""
        if self.skill_clf is None:
            self.skill_clf = joblib.load('models/skill_classifier.pkl')
        
        prediction = self.skill_clf.predict_proba([student_features])
        return {
            'weak': prediction[0][0],
            'needs_improvement': prediction[0][1],
            'strong': prediction[0][2]
        }
    
    def analyze_learning_patterns(self, student_responses):

        """Analyze learning patterns using clustering"""
        # Prepare features
        features = []
        for response in student_responses:
            feature_vector = [
                response['accuracy'],
                response['avg_time'],
                response['consistency'],
                response['confidence']
            ]
            features.append(feature_vector)
        
        X = np.array(features)
        X_scaled = self.scaler.fit_transform(X)
        
        # Apply K-means clustering
        self.student_cluster_model = KMeans(n_clusters=4, random_state=42)
        clusters = self.student_cluster_model.fit_predict(X_scaled)
        
        # Reduce dimensions for visualization
        X_pca = self.pca.fit_transform(X_scaled)
        
        return {
            'clusters': clusters.tolist(),
            'pca_components': X_pca.tolist(),
            'cluster_centers': self.student_cluster_model.cluster_centers_.tolist()
        }
    
    def calculate_skill_gap_score(self, student_performance):
        """Calculate comprehensive skill gap score using ML"""
        scores = {}
        
        for skill, performance in student_performance.items():
            # Extract metrics
            accuracy = performance.get('accuracy', 0)
            time_spent = performance.get('avg_time', 0)
            confidence = performance.get('confidence', 3)
            attempts = performance.get('attempts', 1)
            
            # Calculate weighted score
            time_factor = 1 / (1 + np.exp((time_spent - 120) / 30))  # Sigmoid for time
            confidence_factor = confidence / 5
            attempt_factor = 1 / np.sqrt(attempts)
            
            # Composite score
            composite_score = (

                0.6 * accuracy +
                0.2 * time_factor +
                0.1 * confidence_factor +
                0.1 * attempt_factor
            ) * 100
            
            # Apply skill dependencies penalty
            dependency_penalty = self._calculate_dependency_penalty(skill, student_performance)
            final_score = composite_score * (1 - dependency_penalty)
            
            scores[skill] = {
                'raw_score': composite_score,
                'final_score': final_score,
                'penalty': dependency_penalty,
                'level': self._classify_level(final_score)
            }
        

        return scores
    
    def _calculate_dependency_penalty(self, target_skill, student_performance):
        """Calculate penalty based on prerequisite skill performance"""
        prerequisites = self.skill_dependencies.get(target_skill, [])
        
        if not prerequisites:
            return 0
        
        prerequisite_scores = []
        for prereq in prerequisites:
            if prereq in student_performance:
                prereq_score = student_performance[prereq].get('accuracy', 0)
                prerequisite_scores.append(prereq_score)
            else:

                prerequisite_scores.append(0)
        
        avg_prereq_score = np.mean(prerequisite_scores) if prerequisite_scores else 1
        penalty = max(0, 0.5 * (1 - avg_prereq_score))  # Up to 50% penalty
        
        return penalty
    
    def _classify_level(self, score):
        """Classify skill level with fuzzy logic"""
        if score >= 80:
            return 'Expert'
        elif score >= 65:
            return 'Proficient'
        elif score >= 50:
            return 'Intermediate'
        elif score >= 30:
            return 'Beginner'
        else:

            return 'Novice'
    
    def generate_adaptive_learning_path(self, skill_scores, student_profile):
        """Generate adaptive learning path using reinforcement learning concepts"""
        path = []
        
        # Sort skills by gap (largest gap first)
        skill_gaps = {skill: 100 - score['final_score'] for skill, score in skill_scores.items()}
        sorted_skills = sorted(skill_gaps.items(), key=lambda x: x[1], reverse=True)
        
        for skill, gap in sorted_skills:
            if gap > 20:  # Only include skills with significant gap
                # Determine learning resources based on student profile
                resources = self._select_resources(
                    skill, 
                    skill_scores[skill]['level'],
                    student_profile['learning_style']
                )
                
                # Estimate time based on gap and student's pace
                estimated_time = self._estimate_learning_time(
                    gap,
                    student_profile['pace_factor'],
                    skill_scores[skill]['level']
                )
                
                path.append({
                    'skill': skill,
                    'skill_name': self._get_skill_name(skill),

                    'gap_score': gap,
                    'current_level': skill_scores[skill]['level'],
                    'target_level': 'Proficient',
                    'resources': resources,
                    'estimated_time_hours': estimated_time,
                    'priority': len(path) + 1,
                    'prerequisites': self.skill_dependencies.get(skill, [])
                })
        
        # Add recommended projects
        if len(path) >= 3:
            project = self._generate_project_recommendation([p['skill'] for p in path[:3]])
            path.append({
                'type': 'project',
                'project': project,
                'estimated_time_hours': 8,

                'priority': len(path) + 1
            })
        
        return path
    
    def _select_resources(self, skill, level, learning_style):
        """Select appropriate learning resources"""
        resources = {
            'Visual': [
                f"YouTube: {skill} tutorials for {level}",
                f"Interactive: Code visualization for {skill}",
                f"Infographic: {skill} concepts cheat sheet"
            ],
            'Textual': [
                f"Article: Comprehensive guide to {skill}",

                f"Book: Chapter on {skill} for {level}",
                f"Documentation: Official Python docs for {skill}"
            ],
            'Hands-on': [
                f"Codecademy: Interactive {skill} course",
                f"Exercism: {skill} practice problems",
                f"Project: Mini-project using {skill}"
            ],
            'Mixed': [
                f"Udemy: Complete {skill} course",
                f"Coursera: {skill} specialization",
                f"Practice: Mixed exercises for {skill}"
            ]
        }
        
        return resources.get(learning_style, 

resources['Mixed'])
    
    def _estimate_learning_time(self, gap, pace_factor, current_level):
        """Estimate learning time in hours"""
        base_times = {
            'Novice': 10,
            'Beginner': 6,
            'Intermediate': 4,
            'Proficient': 2,
            'Expert': 1
        }
        
        base_time = base_times.get(current_level, 4)
        adjusted_time = base_time * (gap / 100) * pace_factor
        return max(1, min(20, adjusted_time))
    
    def _get_skill_name(self, skill_code):
        """Get skill name from code"""

        skill_names = {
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
        return skill_names.get(skill_code, 'Unknown Skill')
    
    def _generate_project_recommendation(self, top_skills):
        """Generate project recommendation based on top skills"""
        projects = {

            ('S3', 'S4', 'S5'): 'Build a Calculator App',
            ('S4', 'S7', 'S8'): 'Implement Sorting Visualizer',
            ('S5', 'S9', 'S10'): 'Create Student Management System',
            ('S3', 'S6', 'S7'): 'Build Quiz Application with Error Handling',
            ('S1', 'S4', 'S8'): 'Number Guessing Game with AI'
        }
        
        skill_tuple = tuple(sorted(top_skills))
        return projects.get(skill_tuple, 'Build a Portfolio Project')
    
    def predict_next_questions(self, student_id, skill_tag, history):
        """Predict next questions for adaptive testing"""
        # Based on student history, predict difficulty level
        if not history:
            return {'difficulty': 3, 'count': 5}
        
        avg_accuracy = np.mean([h['accuracy'] for h in history])
        avg_time = np.mean([h['time'] for h in history])
        
        # Adjust difficulty based on performance
        if avg_accuracy > 0.8:
            difficulty = min(5, 3 + 1)  # Increase difficulty
        elif avg_accuracy < 0.4:
            difficulty = max(1, 3 - 1)  # Decrease difficulty
        else:
            difficulty = 3
        
        # Adjust count based on time

        if avg_time < 45:
            count = 7  # Fast learner, more questions
        elif avg_time > 120:
            count = 3  # Slow learner, fewer questions
        else:
            count = 5
        
        return {
            'difficulty': difficulty,
            'count': count,
            'skill_focus': skill_tag
        }

# Initialize ML Engine
ml_engine = MLEngine()