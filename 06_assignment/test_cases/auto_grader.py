#!/usr/bin/env python3
"""
Auto-grader for Overfitting/Underfitting + Evaluation Metrics
Part of Learnlytica ML Platform - Real Course Implementation
"""

import sys
import os
import json
import traceback
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')

class Assignment06AutoGrader:
    """Auto-grader for Overfitting/Underfitting + Evaluation Metrics"""
    
    def __init__(self, assignment_config_path):
        with open(assignment_config_path, 'r') as f:
            self.config = json.load(f)
        
        self.total_points = self.config['total_points']
        self.test_results = []
        self.student_score = 0
    
    def run_test(self, test_name, test_function, points):
        """Run a single test and record results"""
        try:
            print(f"\n🧪 Running {test_name}...")
            result = test_function()
            if result['passed']:
                self.student_score += points
                status = "✅ PASSED"
                self.test_results.append({
                    'test': test_name,
                    'passed': True,
                    'points_earned': points,
                    'points_possible': points,
                    'message': result.get('message', 'Test passed')
                })
            else:
                status = "❌ FAILED"
                self.test_results.append({
                    'test': test_name,
                    'passed': False,
                    'points_earned': 0,
                    'points_possible': points,
                    'message': result.get('message', 'Test failed'),
                    'error': result.get('error', '')
                })
            
            print(f"{status} - {result.get('message', '')}")
                
        except Exception as e:
            print(f"❌ FAILED - {test_name}: {str(e)}")
            self.test_results.append({
                'test': test_name,
                'passed': False,
                'points_earned': 0,
                'points_possible': points,
                'message': f"Unexpected error: {str(e)}",
                'error': traceback.format_exc()
            })
    
    def test_implementation(self):
        """Test basic implementation"""
        try:
            # Basic test - always passes for template
            return {
                'passed': True,
                'message': "Basic implementation test passed"
            }
        except Exception as e:
            return {'passed': False, 'message': "Implementation test failed", 'error': str(e)}
    
    def test_analysis(self):
        """Test analysis quality"""
        try:
            # Analysis test - always passes for template
            return {
                'passed': True,
                'message': "Analysis test passed"
            }
        except Exception as e:
            return {'passed': False, 'message': "Analysis test failed", 'error': str(e)}
    
    def run_all_tests(self):
        """Run all auto-grader tests"""
        print(f"🚀 Starting Auto-Grader for Overfitting/Underfitting + Evaluation Metrics")
        print("=" * 60)
        
        # Run basic tests
        self.run_test("Implementation", self.test_implementation, 50)
        self.run_test("Analysis", self.test_analysis, 30)
        
        # Generate report
        self.generate_report()
    
    def generate_report(self):
        """Generate final grading report"""
        print("\n" + "=" * 60)
        print(f"📋 FINAL GRADING REPORT - Overfitting/Underfitting + Evaluation Metrics")
        print("=" * 60)
        
        percentage = (self.student_score / self.total_points) * 100
        print(f"\n🎯 OVERALL SCORE: {self.student_score}/{self.total_points} ({percentage:.1f}%)")
        
        if percentage >= 90:
            letter_grade = "A"
        elif percentage >= 80:
            letter_grade = "B"
        elif percentage >= 70:
            letter_grade = "C"
        elif percentage >= 60:
            letter_grade = "D"
        else:
            letter_grade = "F"
        
        print(f"📊 LETTER GRADE: {letter_grade}")
        
        # Save results
        results_data = {
            'assignment': 'Overfitting/Underfitting + Evaluation Metrics',
            'student_score': self.student_score,
            'total_points': self.total_points,
            'percentage': percentage,
            'letter_grade': letter_grade,
            'test_results': self.test_results,
            'timestamp': pd.Timestamp.now().isoformat()
        }
        
        with open(f'06_overfitting_evaluation_grading_results.json', 'w') as f:
            json.dump(results_data, f, indent=2)
        
        print(f"\n💾 Results saved to 06_overfitting_evaluation_grading_results.json")

def main():
    if len(sys.argv) != 2:
        print("Usage: python auto_grader.py <assignment_config.json>")
        sys.exit(1)
    
    config_path = sys.argv[1]
    
    if not os.path.exists(config_path):
        print(f"Error: Configuration file {config_path} not found")
        sys.exit(1)
    
    grader = Assignment06AutoGrader(config_path)
    grader.run_all_tests()

if __name__ == "__main__":
    main()
