import json
import numpy as np
from datetime import datetime
from collections import defaultdict
import statistics

class SkillAnalyzer:
    def __init__(self, ml_engine):
        self.ml_engine = ml_engine
        self.skill_weights = {
            'S1': 1.0,  # Logic & Flow
            'S2': 0.9,  # Variables
            'S3': 1.1,  # Conditionals
            'S4': 1.2,  # Loops
            'S5': 1.3,  # Functions
            'S6': 1.0,  # Debugging
            'S7': 1.4,  # Data Structures
            'S8': 1.5,  # Algorithms
            'S9': 1.3,  # OOP
            'S10': 1.0  # File Handling

        }
    
    def analyze_student_performance(self, student_responses, student_info):
        """Comprehensive performance analysis"""
        # Group responses by skill
        skill_responses = self._group_by_skill(student_responses)
        
        # Calculate skill metrics
        skill_metrics = {}
        for skill, responses in skill_responses.items():
            skill_metrics[skill] = self._calculate_skill_metrics(responses)
        
        # Apply ML analysis
        ml_scores = self.ml_engine.calculate_skill_gap_score(skill_metrics)

        
        # Calculate overall score
        overall_score = self._calculate_overall_score(ml_scores)
        
        # Identify patterns
        patterns = self._identify_learning_patterns(skill_metrics)
        
        # Generate insights
        insights = self._generate_insights(ml_scores, patterns, student_info)
        
        return {
            'skill_scores': ml_scores,
            'overall_score': overall_score,
            'patterns': patterns,
            'insights': insights,
            'timestamp': 

datetime.now().isoformat()
        }
    
    def _group_by_skill(self, responses):
        """Group responses by skill tag"""
        grouped = defaultdict(list)
        
        for response in responses:
            skill = response.get('skill_tag', 'S1')
            grouped[skill].append(response)
        
        return dict(grouped)
    
    def _calculate_skill_metrics(self, responses):
        """Calculate comprehensive metrics for a skill"""
        if not responses:
            return {
                'accuracy': 0,
                'avg_time': 0,

                'consistency': 0,
                'confidence': 3,
                'attempts': 0,
                'total_questions': 0
            }
        
        correct = sum(1 for r in responses if r.get('is_correct', False))
        total = len(responses)
        accuracy = correct / total if total > 0 else 0
        
        times = [r.get('time_taken', 60) for r in responses]
        avg_time = statistics.mean(times) if times else 60
        
        confidences = [r.get('confidence_level', 3) for r in responses]
        avg_confidence = statistics.mean(confidences) if confidences else 3
        
        # Calculate consistency (variance in accuracy across question types)
        question_types = defaultdict(list)
        for r in responses:
            q_type = r.get('question_type', 'MCQ')
            question_types[q_type].append(r.get('is_correct', False))
        
        type_accuracies = []
        for q_type, type_responses in question_types.items():
            if type_responses:
                type_correct = sum(type_responses)
                type_accuracy = type_correct / len(type_responses)
                type_accuracies.append(type_accuracy)

        
        consistency = 1 - statistics.stdev(type_accuracies) if len(type_accuracies) > 1 else 1
        
        return {
            'accuracy': accuracy,
            'avg_time': avg_time,
            'consistency': consistency,
            'confidence': avg_confidence,
            'attempts': len(responses),
            'total_questions': total,
            'question_types': dict(question_types)
        }
    
    def _calculate_overall_score(self, skill_scores):
        """Calculate weighted overall score"""
        total_weighted = 0
        total_weight = 0

        
        for skill, data in skill_scores.items():
            weight = self.skill_weights.get(skill, 1.0)
            score = data.get('final_score', 0)
            
            total_weighted += score * weight
            total_weight += weight
        
        return total_weighted / total_weight if total_weight > 0 else 0
    
    def _identify_learning_patterns(self, skill_metrics):
        """Identify learning patterns and anomalies"""
        patterns = {
            'fast_learner': False,
            'needs_foundation': False,
            'theoretical_strong': False,
            'practical_weak': False,

            'inconsistent': False,
            'confident_but_wrong': False
        }
        
        # Check for fast learner (high accuracy, low time)
        fast_skills = []
        for skill, metrics in skill_metrics.items():
            if metrics['accuracy'] > 0.8 and metrics['avg_time'] < 45:
                fast_skills.append(skill)
        
        if len(fast_skills) >= 3:
            patterns['fast_learner'] = True
            patterns['fast_skills'] = fast_skills
        
        # Check for foundation issues
        foundation_skills = ['S1', 'S2', 'S3']
        foundation_scores = [skill_metrics.get(s, {}).get('accuracy', 0) for 

s in foundation_skills]
        if any(score < 0.5 for score in foundation_scores):
            patterns['needs_foundation'] = True
            patterns['weak_foundation_skills'] = [
                skill for skill in foundation_skills 
                if skill_metrics.get(skill, {}).get('accuracy', 0) < 0.5
            ]
        
        # Check theoretical vs practical
        if 'question_types' in skill_metrics.get('S1', {}):
            theoretical_types = ['MCQ', 'Logic']
            practical_types = ['Code', 'Bug']
            
            theoretical_acc = []
            practical_acc = []
            
            for skill, metrics in skill_metrics.items():

                if 'question_types' in metrics:
                    for q_type, responses in metrics['question_types'].items():
                        if q_type in theoretical_types:
                            theoretical_acc.extend(responses)
                        elif q_type in practical_types:
                            practical_acc.extend(responses)
            
            if theoretical_acc and practical_acc:
                theoretical_score = sum(theoretical_acc) / len(theoretical_acc)
                practical_score = sum(practical_acc) / len(practical_acc)
                
                if theoretical_score > 0.7 and practical_score < 0.4:
                    patterns['theoretical_strong'] = True
                elif theoretical_score < 0.4 and practical_score > 0.7:
                    patterns['practical_strong'] = True
        
        # Check confidence vs accuracy mismatch
        for skill, metrics in skill_metrics.items():
            if metrics['confidence'] > 4 and metrics['accuracy'] < 0.3:
                patterns['confident_but_wrong'] = True
                patterns['overconfident_skills'] = patterns.get('overconfident_skills', []) + [skill]
        
        return patterns
    
    def _generate_insights(self, skill_scores, patterns, student_info):
        """Generate personalized insights"""

        insights = []
        
        # Overall performance insight
        overall = skill_scores.get('overall', {}).get('final_score', 0)
        if overall >= 75:
            insights.append("🎯 Excellent overall performance! You have strong fundamentals.")
        elif overall >= 50:
            insights.append("📚 Good progress! Focus on weak areas to reach the next level.")
        else:
            insights.append("🚀 Starting strong! Build your foundation with basic concepts.")
        
        # Pattern-based insights
        if patterns.get('needs_foundation'):
            weak_skills = patterns.get('weak_foundation_skills', [])
            insights.append(f"⚠️  Focus on foundation skills: {', '.join(weak_skills)}")
        
        if patterns.get('fast_learner'):
            insights.append("⚡ You're a fast learner! Consider more challenging topics.")
        
        if patterns.get('confident_but_wrong'):
            overconfident = patterns.get('overconfident_skills', [])
            insights.append(f"🤔 Review {', '.join(overconfident)} - confidence exceeds accuracy")
        
        if patterns.get('theoretical_strong'):
            insights.append("📖 Strong theoretical knowledge! Apply it with more coding practice.")
        
        # Skill-specific insights

        weak_skills = []
        strong_skills = []
        
        for skill, data in skill_scores.items():
            if isinstance(data, dict):
                score = data.get('final_score', 0)
                if score < 40:
                    weak_skills.append(skill)
                elif score > 80:
                    strong_skills.append(skill)
        
        if weak_skills:
            insights.append(f"🎯 Priority skills to improve: {', '.join(weak_skills[:3])}")
        
        if strong_skills:
            insights.append(f"🌟 Your strongest skills: {', '.join(strong_skills[:3])}")
        
        # Learning style insight
        learning_style = student_info.get('learning_style', 'Mixed')
        insights.append(f"📚 Recommended learning style: {learning_style}-focused resources")
        
        return insights