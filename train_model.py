"""
ML Model Training Script
Trains Random Forest model on comprehensive dataset
"""

import sqlite3
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import os
from datetime import datetime

class ModelTrainer:
    def __init__(self, db_path='skill_analyzer.db'):
        self.db_path = db_path
        self.scaler = StandardScaler()
        self.rf_model = None
        
    def load_data_from_db(self):
        """Load training data from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get all responses with question info
        cursor.execute('''
            SELECT 
                r.selected_answer,
                r.is_correct,
                r.time_taken,
                r.confidence_level,
                q.skill_tag,
                q.difficulty
            FROM responses r
            JOIN questions q ON r.question_id = q.question_id
        ''')
        
        data = cursor.fetchall()
        conn.close()
        
        if not data:
            print("⚠️ No response data found in database. Generating synthetic training data...")
            return self._generate_synthetic_training_data()
        
        return data
    
    def _generate_synthetic_training_data(self):
        """Generate synthetic training data for model initialization"""
        np.random.seed(42)
        data = []
        
        # Generate 500 synthetic training samples across all skills
        for _ in range(500):
            difficulty = np.random.randint(1, 6)
            confidence = np.random.randint(1, 6)
            time_taken = np.random.randint(20, 180)
            is_correct = np.random.choice([0, 1], p=[0.4, 0.6])
            skill = f"S{np.random.randint(1, 11)}"
            
            # Create some correlation: higher confidence and lower time generally means correct
            if confidence >= 4 and time_taken < 60:
                is_correct = 1
            elif confidence <= 2 and time_taken > 120:
                is_correct = 0
            
            data.append((f"Option {np.random.choice(['A', 'B', 'C', 'D'])}", is_correct, 
                        time_taken, confidence, skill, difficulty))
        
        print(f"✅ Generated {len(data)} synthetic training samples")
        return data
    
    def prepare_features(self, data):
        """Prepare features for model training"""
        X = []
        y = []
        
        skill_map = {f'S{i}': i for i in range(1, 11)}
        
        for record in data:
            selected_answer, is_correct, time_taken, confidence, skill, difficulty = record
            
            # Feature engineering
            features = [
                time_taken,  # How long student took
                confidence,  # Confidence level (1-5)
                difficulty,  # Question difficulty (1-5)
                skill_map.get(skill, 5),  # Skill encoded
                1 if time_taken < 45 else 0,  # Fast responder
                1 if confidence >= 4 else 0,  # High confidence
                1 if difficulty >= 4 else 0,  # Hard question
            ]
            
            X.append(features)
            y.append(is_correct)
        
        return np.array(X), np.array(y)
    
    def train_model(self):
        """Train Random Forest model"""
        print("🤖 Loading data...")
        data = self.load_data_from_db()
        
        print("📊 Preparing features...")
        X, y = self.prepare_features(data)
        
        print(f"📈 Training data size: {len(X)} samples")
        print(f"   - Correct answers: {np.sum(y)}")
        print(f"   - Incorrect answers: {len(y) - np.sum(y)}")
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train Random Forest
        print("🎯 Training Random Forest Classifier...")
        self.rf_model = RandomForestClassifier(
            n_estimators=100,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            class_weight='balanced',
            n_jobs=-1
        )
        
        self.rf_model.fit(X_train, y_train)
        
        # Evaluate
        train_score = self.rf_model.score(X_train, y_train)
        test_score = self.rf_model.score(X_test, y_test)
        
        print(f"\n✅ Model Training Complete!")
        print(f"   Training Accuracy: {train_score:.2%}")
        print(f"   Testing Accuracy: {test_score:.2%}")
        
        # Feature importance
        print("\n📊 Feature Importance:")
        features = ['Time Taken', 'Confidence Level', 'Difficulty', 'Skill', 
                   'Fast Responder', 'High Confidence', 'Hard Question']
        importance = self.rf_model.feature_importances_
        
        for feat, imp in sorted(zip(features, importance), key=lambda x: x[1], reverse=True):
            print(f"   {feat}: {imp:.2%}")
        
        # Save model
        self.save_model()
        self.save_scaler()
        
        return self.rf_model
    
    def save_model(self):
        """Save trained model to disk"""
        models_dir = 'models'
        os.makedirs(models_dir, exist_ok=True)
        
        model_path = os.path.join(models_dir, 'skill_classifier.pkl')
        joblib.dump(self.rf_model, model_path)
        print(f"\n💾 Model saved to: {model_path}")
    
    def save_scaler(self):
        """Save scaler to disk"""
        models_dir = 'models'
        os.makedirs(models_dir, exist_ok=True)
        
        scaler_path = os.path.join(models_dir, 'scaler.pkl')
        joblib.dump(self.scaler, scaler_path)
        print(f"💾 Scaler saved to: {scaler_path}")
    
    def predict_skill_mastery(self, time_taken, confidence, difficulty, skill):
        """Predict if student will answer correctly"""
        if self.rf_model is None:
            model_path = 'models/skill_classifier.pkl'
            if os.path.exists(model_path):
                self.rf_model = joblib.load(model_path)
            else:
                print("⚠️ Model not found. Training new model...")
                self.train_model()
        
        skill_map = {f'S{i}': i for i in range(1, 11)}
        
        features = np.array([[
            time_taken,
            confidence,
            difficulty,
            skill_map.get(skill, 5),
            1 if time_taken < 45 else 0,
            1 if confidence >= 4 else 0,
            1 if difficulty >= 4 else 0
        ]])
        
        features_scaled = self.scaler.transform(features)
        prediction = self.rf_model.predict_proba(features_scaled)[0]
        
        return {
            'incorrect': prediction[0],
            'correct': prediction[1]
        }

# Main execution
if __name__ == '__main__':
    print("=" * 60)
    print("     AI Skill Assessment - ML Model Training")
    print("=" * 60)
    
    trainer = ModelTrainer()
    trainer.train_model()
    
    print("\n✨ Model training complete! Ready for deployment.")
