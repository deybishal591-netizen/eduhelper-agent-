# EduHelper Agent - AI Tutor for Students
# Capstone Project for Google AI Agents Intensive Course

import google.generativeai as genai
import json
from datetime import datetime

class EduHelperAgent:
    def __init__(self, api_key):
        """Initialize the agent with Gemini API"""
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        self.student_memory = {}  # Simple memory storage
        self.session_history = []  # Session tracking
        
    def explain_concept(self, concept, grade_level):
        """Explain educational concepts based on grade level"""
        prompt = f"""
        Explain the concept '{concept}' for a {grade_level} grade student.
        Make it engaging and easy to understand.
        Use simple language and provide 2-3 examples.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error explaining concept: {str(e)}"
    
    def create_study_plan(self, topic, hours_available, days):
        """Create personalized study plan"""
        prompt = f"""
        Create a study plan for learning '{topic}'.
        Available time: {hours_available} hours over {days} days.
        Include:
        1. Daily learning objectives
        2. Practice exercises
        3. Review sessions
        4. Progress checkpoints
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error creating study plan: {str(e)}"
    
    def answer_question(self, question, context=""):
        """Answer student questions with context"""
        prompt = f"""
        Student question: {question}
        Context: {context}
        
        Provide a clear, educational answer. If you're not sure, suggest resources to learn more.
        """
        
        try:
            response = self.model.generate_content(prompt)
            
            # Store in memory (simple implementation)
            session_data = {
                'timestamp': datetime.now().isoformat(),
                'question': question,
                'answer': response.text
            }
            self.session_history.append(session_data)
            
            return response.text
        except Exception as e:
            return f"Error answering question: {str(e)}"
    
    def get_session_summary(self):
        """Provide summary of current session"""
        if not self.session_history:
            return "No session history available."
        
        summary = f"Session Summary ({len(self.session_history)} interactions):\n"
        for i, session in enumerate(self.session_history, 1):
            summary += f"{i}. Q: {session['question'][:50]}...\n"
        
        return summary

# Multi-agent system example
class MultiAgentEduSystem:
    def __init__(self, api_key):
        self.concept_explainer = EduHelperAgent(api_key)
        self.study_planner = EduHelperAgent(api_key)
        self.qna_agent = EduHelperAgent(api_key)
    
    def comprehensive_help(self, topic, grade_level, question):
        """Use multiple agents to provide comprehensive help"""
        results = {}
        
        # Sequential agent execution
        results['concept_explanation'] = self.concept_explainer.explain_concept(topic, grade_level)
        results['study_plan'] = self.study_planner.create_study_plan(topic, 10, 7)  # 10 hours over 7 days
        results['question_answer'] = self.qna_agent.answer_question(question, topic)
        
        return results

# Custom tools for enhanced functionality
class EducationalTools:
    @staticmethod
    def validate_grade_level(level):
        """Tool to validate grade level input"""
        try:
            level = int(level)
            if 1 <= level <= 12:
                return f"Grade {level} validated"
            else:
                return "Please enter grade between 1-12"
        except:
            return "Please enter a valid number for grade level"
    
    @staticmethod
    def get_learning_resources(topic):
        """Tool to suggest learning resources"""
        resources = {
            'math': ['Khan Academy Math', 'IXL Math', 'Prodigy Game'],
            'science': ['NASA Kids', 'National Geographic Kids', 'Science Buddies'],
            'history': ['History for Kids', 'Ducksters History', 'BBC Bitesize'],
            'english': ['ReadWorks', 'Storyline Online', 'Grammar Monster']
        }
        
        topic_lower = topic.lower()
        for key, value in resources.items():
            if key in topic_lower:
                return f"Suggested resources for {topic}: {', '.join(value)}"
        
        return f"General learning resources: Khan Academy, YouTube Education, Quizlet"

# Demo function to showcase the agent
def demo_eduhelper():
    """Run a demonstration of the EduHelper Agent"""
    # IMPORTANT: Replace with your actual API key
    API_KEY = "YOUR_API_KEY_HERE"
    
    if API_KEY == "YOUR_API_KEY_HERE":
        print("🔑 Please replace 'YOUR_API_KEY_HERE' with your actual Google AI API key")
        print("   Get it from: https://aistudio.google.com/app/apikey")
        return
    
    # Initialize the multi-agent system
    edu_system = MultiAgentEduSystem(API_KEY)
    tools = EducationalTools()
    
    print("🎓 Welcome to EduHelper Agent - AI Tutor for Students!")
    print("=" * 50)
    
    # Example educational scenario
    topic = "photosynthesis"
    grade = "5"
    question = "Why do plants need sunlight?"
    
    print(f"\n📚 Student Request:")
    print(f"   Topic: {topic}")
    print(f"   Grade Level: {grade}")
    print(f"   Question: {question}")
    
    print(f"\n🔧 Using Custom Tools:")
    print(f"   Grade Validation: {tools.validate_grade_level(grade)}")
    print(f"   Learning Resources: {tools.get_learning_resources(topic)}")
    
    print(f"\n🤖 Multi-Agent System Results:")
    print("=" * 30)
    
    # Use multi-agent system (sequential execution)
    results = edu_system.comprehensive_help(topic, grade, question)
    
    print("\n1. CONCEPT EXPLANATION:")
    print("-" * 20)
    print(results['concept_explanation'][:300] + "..." if len(results['concept_explanation']) > 300 else results['concept_explanation'])
    
    print("\n2. STUDY PLAN:")
    print("-" * 20)
    print(results['study_plan'][:300] + "..." if len(results['study_plan']) > 300 else results['study_plan'])
    
    print("\n3. QUESTION ANSWER:")
    print("-" * 20)
    print(results['question_answer'][:300] + "..." if len(results['question_answer']) > 300 else results['question_answer'])
    
    print(f"\n💾 Session Memory Demonstration:")
    print("-" * 20)
    print(edu_system.qna_agent.get_session_summary())
    
    print(f"\n✅ Demo completed successfully!")
    print(f"   Key Features Demonstrated:")
    print(f"   • Multi-agent system with sequential execution")
    print(f"   • Custom tools for validation and resources")
    print(f"   • Session memory and state management")

# Run the demo when script is executed directly
if __name__ == "__main__":
    demo_eduhelper()
