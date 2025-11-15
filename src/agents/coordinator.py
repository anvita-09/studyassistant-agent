from planner_agent import PlannerAgent
from quiz_agent import QuizAgent
from clarifier_agent import ClarifierAgent

class CoordinatorAgent:
    def __init__(self):
        self.planner = PlannerAgent()
        self.quiz = QuizAgent()
        self.clarifier = ClarifierAgent()
    def run(self):
        print("Coordinator running StudyAssistant Agent workflow...")
        print(self.planner.run())
        print(self.quiz.run())
        print(self.clarifier.run())
