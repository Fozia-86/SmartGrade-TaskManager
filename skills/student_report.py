import sys
import os
from sqlmodel import Session, create_engine, select

# --- 🎓 Teacher Skill: Auto-Path Fix ---
# This line shows main.py out of this path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from main import Task  # Ab 'main' mil jayega
except ImportError:
    print("❌ Error: 'main.py' nahi mili. Yaqeen karein ke aap main folder ke andar hain.")

# Database  location 
sqlite_url = "sqlite:///database.db"
engine = create_engine(sqlite_url)

def generate_teacher_report():
    print("\n" + "="*40)
    print("🎓 SMART-GRADE: TEACHER'S DAILY REPORT")
    print("="*40)
    
    try:
        with Session(engine) as session:
            # Only completed assignments pick
            statement = select(Task).where(Task.is_completed == True)
            results = session.exec(statement).all()
            
            if not results:
                print("📝 Note: Abhi tak kisi student ne kaam mukammal nahi kiya.")
            else:
                print(f"✅ Total Completed Assignments: {len(results)}")
                print("-" * 40)
                for task in results:
                    print(f"📌 {task.title} (Priority: {task.priority})")
    except Exception as e:
        print(f"⚠️ Database Error: {e}")
        
    print("="*40 + "\n")

if __name__ == "__main__":
    generate_teacher_report()