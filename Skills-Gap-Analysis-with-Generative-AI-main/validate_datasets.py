
import json
import os

def validate_datasets():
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
    
    errors = []
    total_files = 0
    total_questions = 0
    
    for main_topic, subtopics in structure.items():
        main_dir = os.path.join(base_dir, main_topic)
        if not os.path.isdir(main_dir):
            errors.append(f"Directory missing: {main_dir}")
            continue
            
        for subtopic in subtopics:
            file_path = os.path.join(main_dir, f"{subtopic}.json")
            if not os.path.exists(file_path):
                errors.append(f"File missing: {file_path}")
                continue
            
            total_files += 1
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                    
                if not isinstance(data, list):
                    errors.append(f"Invalid format (not a list): {file_path}")
                    continue
                    
                if len(data) != 50:
                    errors.append(f"Wrong question count ({len(data)}) in {file_path}")
                
                total_questions += len(data)
                
                for i, q in enumerate(data):
                    required_fields = ["question", "options", "correctAnswer", "difficulty", "topic"]
                    for field in required_fields:
                        if field not in q:
                            errors.append(f"Missing field '{field}' in {file_path} at index {i}")
                    
                    if not isinstance(q.get("options"), list) or len(q.get("options", [])) != 4:
                        errors.append(f"Invalid options in {file_path} at index {i}")
                        
            except Exception as e:
                errors.append(f"Error reading {file_path}: {str(e)}")
                
    if errors:
        print("Validation errors found:")
        for err in errors:
            print(f"- {err}")
        return False
    else:
        print(f"Validation successful! {total_files} files validated with {total_questions} total questions.")
        # Sample check for the first question to see if it's professional
        print("Sample data check from Technical/DSA:")
        with open(os.path.join(base_dir, "technical-interview/data-structures-algorithms.json"), "r") as f:
            sample = json.load(f)[0]
            print(f"Q: {sample['question']}")
        return True

if __name__ == "__main__":
    if validate_datasets():
        exit(0)
    else:
        exit(1)
