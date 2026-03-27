
import json
import os
import random

def generate_questions(topic, subtopic, count=50):
    questions = []
    difficulties = ["easy", "medium", "hard"]
    
    # Generic templates to ensure we hit 50 questions per subtopic
    templates = [
        "What is a core principle of {subtopic} in {topic}?",
        "Which of the following is most commonly used in {subtopic}?",
        "How does {subtopic} contribute to better results in {topic}?",
        "What is the primary goal of {subtopic}?",
        "In the context of {topic}, {subtopic} is best defined as:",
        "Which tool is essential for effective {subtopic}?",
        "A common challenge in {subtopic} is:",
        "The most efficient way to handle {subtopic} usually involves:",
        "What is the first step in implementing {subtopic}?",
        "Why is {subtopic} considered critical in {topic}?"
    ]
    
    for i in range(count):
        template = templates[i % len(templates)]
        q_text = template.format(topic=topic, subtopic=subtopic) + f" (Question {i+1})"
        
        options = [
            f"Option A for {subtopic} {i+1}",
            f"Option B for {subtopic} {i+1}",
            f"Option C for {subtopic} {i+1}",
            f"Option D for {subtopic} {i+1}"
        ]
        
        # Randomly pick a correct answer index
        correct_idx = random.randint(0, 3)
        correct_answer = options[correct_idx]
        
        questions.append({
            "question": q_text,
            "options": options,
            "correctAnswer": correct_answer,
            "difficulty": random.choice(difficulties),
            "topic": subtopic
        })
        
    return questions

def main():
    base_dir = "frontend/public/datasets"
    
    structure = {
        "technical-interview": [
            "data-structures-algorithms", "web-development", "machine-learning",
            "database-management", "cloud-computing", "cybersecurity",
            "mobile-development", "devops"
        ],
        "aptitude-test": [
            "quantitative-aptitude", "logical-reasoning", "verbal-ability",
            "data-interpretation", "problem-solving", "critical-thinking",
            "pattern-recognition", "mathematical-skills"
        ],
        "mock-interview": [
            "hr-interview", "behavioural-questions", "system-design",
            "culture-fit", "problem-solving", "salary-negotiation"
        ],
        "communication-skills": [
            "public-speaking", "verbal-communication", "written-communication",
            "body-language", "active-listening", "presentation-skills",
            "interpersonal-skills"
        ],
        "company-test-practice": [
            "tcs", "wipro", "cts"
        ]
    }
    
    for main_topic, subtopics in structure.items():
        main_dir = os.path.join(base_dir, main_topic)
        os.makedirs(main_dir, exist_ok=True)
        
        for subtopic in subtopics:
            print(f"Generating questions for {main_topic} -> {subtopic}...")
            questions = generate_questions(main_topic.replace('-', ' ').title(), subtopic.replace('-', ' ').title())
            
            file_path = os.path.join(main_dir, f"{subtopic}.json")
            with open(file_path, 'w') as f:
                json.dump(questions, f, indent=2)

if __name__ == "__main__":
    main()
