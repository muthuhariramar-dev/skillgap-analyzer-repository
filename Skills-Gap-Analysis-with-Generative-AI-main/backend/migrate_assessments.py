import json
import os
import uuid

def migrate():
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    assessments_path = os.path.join(data_dir, 'assessments.json')
    role_assessments_path = os.path.join(data_dir, 'role_assessments.json')
    
    # The deterministic UUID for student@example.com
    student_uuid = str(uuid.uuid5(uuid.NAMESPACE_URL, 'student@example.com'))
    print(f"Assigning all orphaned records to: {student_uuid} (student@example.com)")
    
    # Migrate assessments.json
    if os.path.exists(assessments_path):
        with open(assessments_path, 'r') as f:
            qas = json.load(f)
            
        modified = False
        for q in qas:
            # Reassign all existing records since this is local dev
            if q.get('userEmail') != student_uuid:
                q['userEmail'] = student_uuid
                modified = True
                
        if modified:
            with open(assessments_path, 'w') as f:
                json.dump(qas, f, indent=4)
            print(f"Migrated {len(qas)} records in assessments.json")
    
    # Migrate role_assessments.json
    if os.path.exists(role_assessments_path):
        with open(role_assessments_path, 'r') as f:
            roles = json.load(f)
            
        modified = False
        for r in roles:
            if r.get('userEmail') != student_uuid:
                r['userEmail'] = student_uuid
                modified = True
                
        if modified:
            with open(role_assessments_path, 'w') as f:
                json.dump(roles, f, indent=4)
            print(f"Migrated {len(roles)} records in role_assessments.json")

if __name__ == '__main__':
    migrate()
