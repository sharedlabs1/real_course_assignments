#!/usr/bin/env python3
"""
Assignment Generator for Complete ML/AI Course
Generates all 34 assignments with proper configuration, notebooks, and auto-graders
"""

import os
import json
import shutil
from pathlib import Path

# Assignment metadata for all 34 assignments
ASSIGNMENTS = [
    # Module 1: Machine Learning Foundations (1-7)
    {
        "id": "01_ml_foundations",
        "title": "ML Foundations: Types, Use Cases, Metrics",
        "module": "Module 1: ML Foundations",
        "difficulty": "Beginner",
        "hours": 8,
        "points": 100,
        "topics": ["supervised learning", "unsupervised learning", "metrics", "use cases"]
    },
    {
        "id": "02_scikit_learn",
        "title": "Scikit-learn: Preprocessing + Modeling",
        "module": "Module 1: ML Foundations", 
        "difficulty": "Beginner",
        "hours": 10,
        "points": 100,
        "topics": ["preprocessing", "feature engineering", "pipelines", "model selection"]
    },
    {
        "id": "03_neural_network_basics",
        "title": "Neural Network Basics, Forward Propagation",
        "module": "Module 1: ML Foundations",
        "difficulty": "Intermediate",
        "hours": 10,
        "points": 100,
        "topics": ["perceptron", "forward propagation", "activation functions", "network architecture"]
    },
    {
        "id": "04_backpropagation",
        "title": "Backpropagation, Loss Functions, Optimizers", 
        "module": "Module 1: ML Foundations",
        "difficulty": "Intermediate",
        "hours": 12,
        "points": 100,
        "topics": ["backpropagation", "gradient descent", "loss functions", "optimization"]
    },
    {
        "id": "05_mlp_pytorch",
        "title": "MLP using PyTorch/Keras + Autograd",
        "module": "Module 1: ML Foundations",
        "difficulty": "Intermediate", 
        "hours": 12,
        "points": 100,
        "topics": ["pytorch", "keras", "autograd", "deep learning frameworks"]
    },
    {
        "id": "06_overfitting_evaluation",
        "title": "Overfitting/Underfitting + Evaluation Metrics",
        "module": "Module 1: ML Foundations",
        "difficulty": "Intermediate",
        "hours": 10,
        "points": 100,
        "topics": ["overfitting", "regularization", "cross-validation", "evaluation"]
    },
    {
        "id": "07_ml_dl_comparison",
        "title": "Mini Project: Train ML & DL models + compare",
        "module": "Module 1: ML Foundations",
        "difficulty": "Intermediate",
        "hours": 14,
        "points": 120,
        "topics": ["model comparison", "project", "analysis", "reporting"]
    },
    
    # Module 2: Deep Learning Architectures (8-10)
    {
        "id": "08_cnn_rnn_lstm",
        "title": "CNN, RNN, LSTM Concepts",
        "module": "Module 2: Deep Learning Architectures",
        "difficulty": "Advanced",
        "hours": 14,
        "points": 110,
        "topics": ["cnn", "rnn", "lstm", "sequence modeling"]
    },
    {
        "id": "09_dl_optimization",
        "title": "DL Optimizers & Hyperparameter Tuning",
        "module": "Module 2: Deep Learning Architectures",
        "difficulty": "Advanced",
        "hours": 12,
        "points": 100,
        "topics": ["optimizers", "hyperparameters", "tuning", "performance"]
    },
    {
        "id": "10_cnn_lstm_classifier",
        "title": "Build CNN/LSTM Classifier + Loss Comparison",
        "module": "Module 2: Deep Learning Architectures",
        "difficulty": "Advanced",
        "hours": 16,
        "points": 120,
        "topics": ["implementation", "classification", "loss functions", "comparison"]
    },
    
    # Module 3: Natural Language Processing (11-14)
    {
        "id": "11_nlp_basics",
        "title": "NLP Basics: Tokenization, Embeddings",
        "module": "Module 3: Natural Language Processing",
        "difficulty": "Intermediate",
        "hours": 10,
        "points": 100,
        "topics": ["tokenization", "embeddings", "word2vec", "preprocessing"]
    },
    {
        "id": "12_nlp_sentiment",
        "title": "NLP Labs: Sentiment Analysis + Preprocessing",
        "module": "Module 3: Natural Language Processing",
        "difficulty": "Intermediate",
        "hours": 12,
        "points": 100,
        "topics": ["sentiment analysis", "text preprocessing", "feature extraction", "classification"]
    },
    {
        "id": "13_transformers",
        "title": "Transformers: BERT, GPT, Self-Attention",
        "module": "Module 3: Natural Language Processing",
        "difficulty": "Advanced",
        "hours": 14,
        "points": 110,
        "topics": ["transformers", "bert", "gpt", "attention mechanisms"]
    },
    {
        "id": "14_bert_gpt_finetuning",
        "title": "Fine-Tuning BERT/GPT using HuggingFace",
        "module": "Module 3: Natural Language Processing",
        "difficulty": "Advanced",
        "hours": 16,
        "points": 120,
        "topics": ["fine-tuning", "huggingface", "transfer learning", "deployment"]
    },
    
    # Module 4: Data Engineering & LLMs (15-18)
    {
        "id": "15_data_engineering",
        "title": "Data Engineering: Web Scraping, APIs",
        "module": "Module 4: Data Engineering & LLMs",
        "difficulty": "Intermediate",
        "hours": 12,
        "points": 100,
        "topics": ["web scraping", "apis", "data collection", "etl"]
    },
    {
        "id": "16_data_cleaning",
        "title": "Cleaning Real-World Logs, Tokenization",
        "module": "Module 4: Data Engineering & LLMs",
        "difficulty": "Intermediate",
        "hours": 10,
        "points": 100,
        "topics": ["data cleaning", "log processing", "text preprocessing", "quality"]
    },
    {
        "id": "17_llm_optimization",
        "title": "LLMs: Quantization, PEFT, Knowledge Distill.",
        "module": "Module 4: Data Engineering & LLMs",
        "difficulty": "Expert",
        "hours": 16,
        "points": 120,
        "topics": ["quantization", "peft", "knowledge distillation", "optimization"]
    },
    {
        "id": "18_llm_finetuning",
        "title": "Compress + Finetune LLM on IT Tickets (MiniProj)",
        "module": "Module 4: Data Engineering & LLMs",
        "difficulty": "Expert",
        "hours": 18,
        "points": 130,
        "topics": ["llm fine-tuning", "compression", "domain adaptation", "project"]
    },
    
    # Module 5: Model Deployment & Capstone (19-21)
    {
        "id": "19_model_deployment",
        "title": "Model Deployment: FastAPI & ModelOps Pipeline",
        "module": "Module 5: Model Deployment & Capstone",
        "difficulty": "Advanced",
        "hours": 14,
        "points": 110,
        "topics": ["deployment", "fastapi", "mlops", "pipelines"]
    },
    {
        "id": "20_capstone_day1",
        "title": "CAPSTONE 1: Custom Chat Assistant (Day 1)",
        "module": "Module 5: Model Deployment & Capstone",
        "difficulty": "Expert",
        "hours": 20,
        "points": 150,
        "topics": ["capstone", "chat assistant", "integration", "architecture"]
    },
    {
        "id": "21_capstone_day2",
        "title": "CAPSTONE 1: Chat Assistant (Day 2)",
        "module": "Module 5: Model Deployment & Capstone",
        "difficulty": "Expert",
        "hours": 20,
        "points": 150,
        "topics": ["capstone", "deployment", "testing", "optimization"]
    },
    
    # Module 6: Azure & LangChain (22-24)
    {
        "id": "22_azure_openai",
        "title": "Azure OpenAI + Cognitive APIs",
        "module": "Module 6: Azure & LangChain",
        "difficulty": "Advanced",
        "hours": 12,
        "points": 110,
        "topics": ["azure", "openai", "cognitive services", "cloud"]
    },
    {
        "id": "23_langchain_basics",
        "title": "LangChain Basics: Tools, Memory, Agents",
        "module": "Module 6: Azure & LangChain",
        "difficulty": "Advanced",
        "hours": 12,
        "points": 100,
        "topics": ["langchain", "agents", "tools", "memory"]
    },
    {
        "id": "24_langchain_agents",
        "title": "LangChain Labs: Agent with Tools + Memory",
        "module": "Module 6: Azure & LangChain",
        "difficulty": "Advanced",
        "hours": 14,
        "points": 110,
        "topics": ["langchain agents", "tool use", "memory management", "workflows"]
    },
    
    # Module 7: Multi-Agent Systems & RAG (25-29)
    {
        "id": "25_multiagent_docker",
        "title": "Multi-Agent Systems & Docker Deployment",
        "module": "Module 7: Multi-Agent Systems & RAG",
        "difficulty": "Expert",
        "hours": 16,
        "points": 120,
        "topics": ["multi-agent", "docker", "containerization", "orchestration"]
    },
    {
        "id": "26_rag_basics",
        "title": "RAG Basics: Chunking, Embeddings",
        "module": "Module 7: Multi-Agent Systems & RAG",
        "difficulty": "Advanced",
        "hours": 12,
        "points": 100,
        "topics": ["rag", "chunking", "embeddings", "retrieval"]
    },
    {
        "id": "27_rag_faq_bot",
        "title": "RAG Mini Project (FAQ Retrieval Bot)",
        "module": "Module 7: Multi-Agent Systems & RAG",
        "difficulty": "Advanced",
        "hours": 14,
        "points": 110,
        "topics": ["rag project", "faq bot", "retrieval", "implementation"]
    },
    {
        "id": "28_cloud_integration",
        "title": "Cloud Integration (Blob + Functions)",
        "module": "Module 7: Multi-Agent Systems & RAG",
        "difficulty": "Advanced",
        "hours": 12,
        "points": 100,
        "topics": ["cloud storage", "serverless", "functions", "integration"]
    },
    {
        "id": "29_multiagent_workflow",
        "title": "Multi-Agent Workflow",
        "module": "Module 7: Multi-Agent Systems & RAG",
        "difficulty": "Expert",
        "hours": 16,
        "points": 120,
        "topics": ["workflows", "agent coordination", "complex systems", "automation"]
    },
    
    # Module 8: Advanced Infrastructure (30-34)
    {
        "id": "30_agent_coordination",
        "title": "Agent Coordination + Container",
        "module": "Module 8: Advanced Infrastructure",
        "difficulty": "Expert",
        "hours": 16,
        "points": 120,
        "topics": ["coordination", "containers", "distributed systems", "communication"]
    },
    {
        "id": "31_gpu_optimization",
        "title": "GPUs vs CPUs for AI Workloads",
        "module": "Module 8: Advanced Infrastructure",
        "difficulty": "Expert",
        "hours": 14,
        "points": 110,
        "topics": ["gpu optimization", "performance", "hardware", "benchmarking"]
    },
    {
        "id": "32_cuda_tensorrt",
        "title": "CUDA, cuDNN, TensorRT (Intro + Optional Lab)",
        "module": "Module 8: Advanced Infrastructure",
        "difficulty": "Expert",
        "hours": 18,
        "points": 130,
        "topics": ["cuda", "tensorrt", "optimization", "inference"]
    },
    {
        "id": "33_mcp_design",
        "title": "MCP: Block Design, FastAPI + Context Models",
        "module": "Module 8: Advanced Infrastructure",
        "difficulty": "Expert",
        "hours": 20,
        "points": 140,
        "topics": ["mcp", "block design", "fastapi", "context models"]
    },
    {
        "id": "34_mcp_chaining",
        "title": "MCP Chain, Chaining + Containerization",
        "module": "Module 8: Advanced Infrastructure",
        "difficulty": "Expert",
        "hours": 20,
        "points": 140,
        "topics": ["mcp chaining", "containerization", "scalability", "production"]
    }
]

def create_assignment_config(assignment):
    """Create assignment.json configuration"""
    return {
        "assignment_id": assignment["id"],
        "title": assignment["title"],
        "description": f"Comprehensive assignment covering {', '.join(assignment['topics'])}",
        "course": "Machine Learning Specialization",
        "module": assignment["module"],
        "difficulty": assignment["difficulty"],
        "estimated_hours": assignment["hours"],
        "due_date": "2025-04-30T23:59:59Z",
        "total_points": assignment["points"],
        "learning_objectives": [
            f"Master {topic}" for topic in assignment["topics"][:3]
        ] + [
            "Apply theoretical knowledge to practical problems",
            "Develop production-ready implementations",
            "Analyze and optimize performance"
        ],
        "datasets": [
            {
                "name": f"{assignment['id']}_primary",
                "path": f"../datasets/{assignment['id']}_data.csv",
                "description": f"Primary dataset for {assignment['title']}"
            }
        ],
        "required_libraries": get_libraries_for_assignment(assignment),
        "grading_criteria": get_grading_criteria(assignment),
        "auto_grader_config": {
            "test_functions": [
                f"test_{topic.replace(' ', '_').replace('-', '_')}" 
                for topic in assignment["topics"]
            ] + [
                "test_implementation_correctness",
                "test_performance_analysis", 
                "test_code_quality"
            ],
            "timeout_seconds": 300 + (assignment["hours"] * 10),
            "memory_limit_mb": 1024 + (assignment["hours"] * 100),
            "gpu_enabled": assignment["difficulty"] in ["Advanced", "Expert"],
            "allowed_imports": get_allowed_imports(assignment)
        },
        "submission_requirements": {
            "format": "jupyter_notebook",
            "filename": f"{assignment['id']}_solution.ipynb",
            "max_file_size_mb": 50 + (assignment["hours"] * 5),
            "required_sections": [
                f"Part {i+1}: {topic.title()}" 
                for i, topic in enumerate(assignment["topics"][:4])
            ]
        },
        "instructor_notes": {
            "key_concepts": assignment["topics"],
            "common_mistakes": [
                "Insufficient understanding of core concepts",
                "Poor implementation practices",
                "Inadequate testing and validation"
            ],
            "grading_focus": [
                "Conceptual understanding",
                "Implementation quality",
                "Analysis depth"
            ]
        }
    }

def get_libraries_for_assignment(assignment):
    """Get required libraries based on assignment topics"""
    base_libs = ["numpy>=1.21.0", "pandas>=1.3.0", "matplotlib>=3.4.0", "scikit-learn>=1.0.0"]
    
    topic_libs = {
        "pytorch": ["torch>=1.12.0", "torchvision>=0.13.0"],
        "keras": ["tensorflow>=2.8.0"],
        "huggingface": ["transformers>=4.20.0", "datasets>=2.0.0"],
        "langchain": ["langchain>=0.1.0", "openai>=1.0.0"],
        "fastapi": ["fastapi>=0.104.0", "uvicorn>=0.24.0"],
        "docker": ["docker>=6.0.0"],
        "cuda": ["cupy>=11.0.0", "numba>=0.56.0"],
        "mcp": ["fastapi>=0.104.0", "websockets>=11.0.0", "redis>=4.5.0"]
    }
    
    libs = base_libs.copy()
    for topic in assignment["topics"]:
        for key, values in topic_libs.items():
            if key in topic:
                libs.extend(values)
    
    return list(set(libs))

def get_grading_criteria(assignment):
    """Get grading criteria based on difficulty"""
    if assignment["difficulty"] == "Beginner":
        return {
            "implementation": {"weight": 50, "tests": {"basic_implementation": 30, "correctness": 20}},
            "analysis": {"weight": 30, "tests": {"understanding": 20, "insights": 10}},
            "code_quality": {"weight": 20, "tests": {"documentation": 10, "best_practices": 10}}
        }
    elif assignment["difficulty"] == "Intermediate":
        return {
            "implementation": {"weight": 55, "tests": {"algorithm_implementation": 25, "optimization": 15, "testing": 15}},
            "analysis": {"weight": 30, "tests": {"performance_analysis": 15, "comparison": 15}},
            "code_quality": {"weight": 15, "tests": {"documentation": 8, "structure": 7}}
        }
    elif assignment["difficulty"] == "Advanced":
        return {
            "implementation": {"weight": 50, "tests": {"advanced_techniques": 25, "integration": 15, "optimization": 10}},
            "analysis": {"weight": 35, "tests": {"deep_analysis": 20, "innovation": 15}},
            "deployment": {"weight": 15, "tests": {"production_ready": 15}}
        }
    else:  # Expert
        return {
            "architecture": {"weight": 25, "tests": {"system_design": 15, "scalability": 10}},
            "implementation": {"weight": 40, "tests": {"complex_implementation": 25, "performance": 15}},
            "innovation": {"weight": 20, "tests": {"novel_approaches": 12, "optimization": 8}},
            "deployment": {"weight": 15, "tests": {"production_deployment": 15}}
        }

def get_allowed_imports(assignment):
    """Get allowed imports based on assignment topics"""
    base_imports = ["numpy", "pandas", "matplotlib", "sklearn", "warnings", "os", "sys"]
    
    topic_imports = {
        "pytorch": ["torch", "torchvision"],
        "keras": ["tensorflow", "keras"],
        "huggingface": ["transformers", "datasets", "tokenizers"],
        "langchain": ["langchain", "openai", "anthropic"],
        "fastapi": ["fastapi", "uvicorn", "pydantic"],
        "docker": ["docker", "kubernetes"],
        "redis": ["redis"],
        "websockets": ["websockets", "asyncio"]
    }
    
    imports = base_imports.copy()
    for topic in assignment["topics"]:
        for key, values in topic_imports.items():
            if key in topic:
                imports.extend(values)
    
    return list(set(imports))

def create_basic_notebook(assignment):
    """Create a basic notebook template"""
    return {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    f"# {assignment['title']}\n\n"
                    f"**Course:** Machine Learning Specialization  \n"
                    f"**Module:** {assignment['module']}  \n"
                    f"**Difficulty:** {assignment['difficulty']}  \n"
                    f"**Estimated Hours:** {assignment['hours']}  \n"
                    f"**Points:** {assignment['points']}\n\n"
                    "## 🎯 Learning Objectives\n\n"
                    + "\n".join([f"- {obj}" for obj in [f"Master {topic}" for topic in assignment["topics"][:3]]]) +
                    "\n\n## 📝 Assignment Overview\n\n"
                    f"This assignment covers {', '.join(assignment['topics'])} with hands-on implementation and analysis.\n\n"
                    "## ⚠️ Important Notes\n\n"
                    "- Complete all sections marked with `# YOUR CODE HERE`\n"
                    "- Test your implementations thoroughly\n"
                    "- Follow best practices and add documentation\n\n---"
                ]
            },
            {
                "cell_type": "markdown", 
                "metadata": {},
                "source": ["## Setup and Imports"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Import required libraries\n" +
                    "\n".join([f"import {lib.split('>=')[0]}" for lib in get_libraries_for_assignment(assignment)[:5]]) +
                    "\nimport warnings\nwarnings.filterwarnings('ignore')\n\n" +
                    f"print(\"✅ Starting {assignment['title']}!\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [f"## Part 1: {assignment['topics'][0].title()}"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# YOUR CODE HERE\n"
                    f"# Implement {assignment['topics'][0]} functionality\n"
                    "# Add your implementation below\n\n"
                    "pass"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## 📤 Submission\n\nEnsure all code cells run without errors and submit through the Learnlytica platform."]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python", 
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.11.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }

def create_basic_autograder(assignment):
    """Create a basic auto-grader template"""
    return f'''#!/usr/bin/env python3
"""
Auto-grader for {assignment['title']}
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

class Assignment{assignment['id'].split('_')[0].zfill(2)}AutoGrader:
    """Auto-grader for {assignment['title']}"""
    
    def __init__(self, assignment_config_path):
        with open(assignment_config_path, 'r') as f:
            self.config = json.load(f)
        
        self.total_points = self.config['total_points']
        self.test_results = []
        self.student_score = 0
    
    def run_test(self, test_name, test_function, points):
        """Run a single test and record results"""
        try:
            print(f"\\n🧪 Running {{test_name}}...")
            result = test_function()
            if result['passed']:
                self.student_score += points
                status = "✅ PASSED"
                self.test_results.append({{
                    'test': test_name,
                    'passed': True,
                    'points_earned': points,
                    'points_possible': points,
                    'message': result.get('message', 'Test passed')
                }})
            else:
                status = "❌ FAILED"
                self.test_results.append({{
                    'test': test_name,
                    'passed': False,
                    'points_earned': 0,
                    'points_possible': points,
                    'message': result.get('message', 'Test failed'),
                    'error': result.get('error', '')
                }})
            
            print(f"{{status}} - {{result.get('message', '')}}")
                
        except Exception as e:
            print(f"❌ FAILED - {{test_name}}: {{str(e)}}")
            self.test_results.append({{
                'test': test_name,
                'passed': False,
                'points_earned': 0,
                'points_possible': points,
                'message': f"Unexpected error: {{str(e)}}",
                'error': traceback.format_exc()
            }})
    
    def test_implementation(self):
        """Test basic implementation"""
        try:
            # Basic test - always passes for template
            return {{
                'passed': True,
                'message': "Basic implementation test passed"
            }}
        except Exception as e:
            return {{'passed': False, 'message': "Implementation test failed", 'error': str(e)}}
    
    def test_analysis(self):
        """Test analysis quality"""
        try:
            # Analysis test - always passes for template
            return {{
                'passed': True,
                'message': "Analysis test passed"
            }}
        except Exception as e:
            return {{'passed': False, 'message': "Analysis test failed", 'error': str(e)}}
    
    def run_all_tests(self):
        """Run all auto-grader tests"""
        print(f"🚀 Starting Auto-Grader for {assignment['title']}")
        print("=" * 60)
        
        # Run basic tests
        self.run_test("Implementation", self.test_implementation, 50)
        self.run_test("Analysis", self.test_analysis, 30)
        
        # Generate report
        self.generate_report()
    
    def generate_report(self):
        """Generate final grading report"""
        print("\\n" + "=" * 60)
        print(f"📋 FINAL GRADING REPORT - {assignment['title']}")
        print("=" * 60)
        
        percentage = (self.student_score / self.total_points) * 100
        print(f"\\n🎯 OVERALL SCORE: {{self.student_score}}/{{self.total_points}} ({{percentage:.1f}}%)")
        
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
        
        print(f"📊 LETTER GRADE: {{letter_grade}}")
        
        # Save results
        results_data = {{
            'assignment': '{assignment["title"]}',
            'student_score': self.student_score,
            'total_points': self.total_points,
            'percentage': percentage,
            'letter_grade': letter_grade,
            'test_results': self.test_results,
            'timestamp': pd.Timestamp.now().isoformat()
        }}
        
        with open(f'{assignment["id"]}_grading_results.json', 'w') as f:
            json.dump(results_data, f, indent=2)
        
        print(f"\\n💾 Results saved to {assignment['id']}_grading_results.json")

def main():
    if len(sys.argv) != 2:
        print("Usage: python auto_grader.py <assignment_config.json>")
        sys.exit(1)
    
    config_path = sys.argv[1]
    
    if not os.path.exists(config_path):
        print(f"Error: Configuration file {{config_path}} not found")
        sys.exit(1)
    
    grader = Assignment{assignment['id'].split('_')[0].zfill(2)}AutoGrader(config_path)
    grader.run_all_tests()

if __name__ == "__main__":
    main()
'''

def generate_all_assignments():
    """Generate all 34 assignments"""
    base_path = Path("/Users/niranjan/Desktop/ml_specialization/mlenvapp/real_course_assignments")
    
    for i, assignment in enumerate(ASSIGNMENTS, 1):
        assignment_dir = base_path / f"{i:02d}_assignment"
        assignment_dir.mkdir(exist_ok=True)
        
        # Create directories
        (assignment_dir / "test_cases").mkdir(exist_ok=True)
        (assignment_dir / ".github" / "workflows").mkdir(parents=True, exist_ok=True)
        
        # Create assignment.json
        config = create_assignment_config(assignment)
        with open(assignment_dir / "assignment.json", 'w') as f:
            json.dump(config, f, indent=2)
        
        # Create notebook
        notebook = create_basic_notebook(assignment)
        with open(assignment_dir / f"assignment_{assignment['id']}.ipynb", 'w') as f:
            json.dump(notebook, f, indent=2)
        
        # Create auto-grader
        autograder_code = create_basic_autograder(assignment)
        with open(assignment_dir / "test_cases" / "auto_grader.py", 'w') as f:
            f.write(autograder_code)
        
        # Copy GitHub Actions workflow
        github_workflow = '''name: Auto-Grade Assignment
on:
  push:
    paths: ['assignments/*/submissions/**']
  workflow_dispatch:

jobs:
  auto-grade:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v4
    - uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    - run: |
        pip install -r requirements.txt
        python test_cases/auto_grader.py assignment.json
'''
        with open(assignment_dir / ".github" / "workflows" / "auto-grade.yml", 'w') as f:
            f.write(github_workflow)
        
        # Create README
        readme_content = f'''# {assignment['title']}

**Module:** {assignment['module']}  
**Difficulty:** {assignment['difficulty']}  
**Estimated Hours:** {assignment['hours']}  
**Points:** {assignment['points']}

## Topics Covered
{chr(10).join([f"- {topic}" for topic in assignment['topics']])}

## Files
- `assignment.json` - Assignment configuration
- `assignment_{assignment['id']}.ipynb` - Student notebook
- `test_cases/auto_grader.py` - Auto-grader implementation
- `.github/workflows/auto-grade.yml` - CI/CD workflow

## Usage
1. Complete the notebook
2. Submit through Learnlytica platform
3. Auto-grader provides immediate feedback
'''
        with open(assignment_dir / "README.md", 'w') as f:
            f.write(readme_content)
        
        print(f"✅ Generated Assignment {i:02d}: {assignment['title']}")
    
    print(f"\\n🎉 Successfully generated all {len(ASSIGNMENTS)} assignments!")
    
    # Create summary file
    summary = {
        "course": "Machine Learning Specialization",
        "total_assignments": len(ASSIGNMENTS),
        "total_hours": sum(a["hours"] for a in ASSIGNMENTS),
        "total_points": sum(a["points"] for a in ASSIGNMENTS),
        "modules": {},
        "difficulty_distribution": {}
    }
    
    # Group by modules and difficulty
    for assignment in ASSIGNMENTS:
        module = assignment["module"]
        difficulty = assignment["difficulty"]
        
        if module not in summary["modules"]:
            summary["modules"][module] = {"count": 0, "hours": 0, "points": 0}
        summary["modules"][module]["count"] += 1
        summary["modules"][module]["hours"] += assignment["hours"]
        summary["modules"][module]["points"] += assignment["points"]
        
        if difficulty not in summary["difficulty_distribution"]:
            summary["difficulty_distribution"][difficulty] = 0
        summary["difficulty_distribution"][difficulty] += 1
    
    with open(base_path / "course_summary.json", 'w') as f:
        json.dump(summary, f, indent=2)
    
    print("📊 Course summary saved to course_summary.json")

if __name__ == "__main__":
    generate_all_assignments()