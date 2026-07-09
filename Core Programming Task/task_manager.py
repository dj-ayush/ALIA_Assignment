"""
Task Management & Reminder System - Core Python Script
"""

from datetime import datetime, date
from typing import Dict, List

class Task:
    """Simple Task class to manage video tutorial tasks"""
    
    def __init__(self, lesson_name: str, assigned_to: str, due_date: date):
        """
        Initialize a new task
        
        Args:
            lesson_name: Name of the lesson
            assigned_to: Person assigned to the task
            due_date: Due date of the task
        """
        self.lesson_name = lesson_name
        self.assigned_to = assigned_to
        self.due_date = due_date
        self.status = "Pending"  
        self.stages = [
            "AI Image Creation",
            "Image Voice-over", 
            "Screen Recording",
            "Screen Voice-over",
            "Video Editing"
        ]
        self.completed_stages = []
    
    def complete_stage(self, stage_name: str):
        """
        Mark a specific stage as completed
        
        Args:
            stage_name: Name of the stage to complete
        """
        if stage_name in self.stages and stage_name not in self.completed_stages:
            self.completed_stages.append(stage_name)
            print(f"✓ Stage '{stage_name}' completed for '{self.lesson_name}'")
            
            # Check if all stages are completed
            if len(self.completed_stages) == len(self.stages):
                self.status = "Completed"
                print(f"🎉 All stages completed! Task '{self.lesson_name}' is now COMPLETED!")
    
    def get_progress(self) -> str:
        """Get task progress as percentage"""
        return f"{len(self.completed_stages)}/{len(self.stages)} stages completed"
    
    def check_reminders(self):
        """
        Check task status and send appropriate reminders based on delay
        """
        current_date = date.today()
        
        print(f"\n{'='*60}")
        print(f"📋 TASK: {self.lesson_name}")
        print(f"👤 Assigned to: {self.assigned_to}")
        print(f"📅 Due Date: {self.due_date}")
        print(f"📊 Status: {self.status}")
        print(f"📈 Progress: {self.get_progress()}")
        print(f"{'='*60}")
        
        # Check if task is overdue
        if current_date > self.due_date:
            # Calculate delay in days
            delay_days = (current_date - self.due_date).days
            print(f"⚠️  TASK IS OVERDUE by {delay_days} day(s)!")
            
            # Check if task is not completed
            if self.status != "Completed":
                print("\n📢 REMINDER ESCALATION:")
                
                # Level 1: Email Reminder (delay > 0 days)
                if delay_days > 0:
                    print("  📧 → Send Email Reminder")
                
                # Level 2: WhatsApp Reminder (delay > 2 days)
                if delay_days > 2:
                    print("  💬 → Send WhatsApp Reminder")
                
                # Level 3: IVR Call (delay > 5 days)
                if delay_days > 5:
                    print("  📞 → Trigger IVR Call")
            else:
                print(" Task is completed! No reminders needed.")
        else:
            days_left = (self.due_date - current_date).days
            print(f" Task is ON TIME! {days_left} day(s) remaining.")


def create_sample_tasks() -> List[Task]:
    """
    Create sample tasks for demonstration
    """
    tasks = []
    
    # Task 1: On-time task
    task1 = Task(
        lesson_name="Python Basics Tutorial",
        assigned_to="Ayush Gupta",
        due_date=date(2026, 4, 10)  # Future date
    )
    
    # Task 2: Overdue by 1 day
    task2 = Task(
        lesson_name="FastAPI Advanced",
        assigned_to="John Doe", 
        due_date=date(2026, 3, 20)  # Past date
    )
    
    # Task 3: Overdue by 3 days
    task3 = Task(
        lesson_name="Database Design",
        assigned_to="Jane Smith",
        due_date=date(2026, 3, 15)  # Past date
    )
    
    # Task 4: Overdue by 7 days (should trigger all reminders)
    task4 = Task(
        lesson_name="Frontend React",
        assigned_to="Mike Johnson",
        due_date=date(2026, 3, 10)  # Past date
    )
    
    tasks.extend([task1, task2, task3, task4])
    return tasks


def interactive_mode():
    """
    Interactive mode - let user create and manage tasks
    """
    print("\n" + "="*60)
    print("🎬 AI VIDEO TUTORIAL TASK MANAGER")
    print("="*60)
    
    tasks = []
    
    while True:
        print("\n📌 MENU:")
        print("1. Create New Task")
        print("2. Complete a Stage")
        print("3. Check All Tasks")
        print("4. Run Sample Demo")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            print("\n📝 CREATE NEW TASK")
            lesson = input("Enter lesson name: ")
            assigned = input("Enter assigned to person: ")
            
            # Get due date
            year = int(input("Enter due year (YYYY): "))
            month = int(input("Enter due month (1-12): "))
            day = int(input("Enter due day (1-31): "))
            due = date(year, month, day)
            
            task = Task(lesson, assigned, due)
            tasks.append(task)
            print(f"\n✓ Task '{lesson}' created successfully!")
            
        elif choice == "2":
            if not tasks:
                print("❌ No tasks available. Create a task first!")
                continue
                
            print("\n📋 YOUR TASKS:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task.lesson_name} - {task.status}")
            
            task_num = int(input("\nSelect task number: ")) - 1
            if 0 <= task_num < len(tasks):
                task = tasks[task_num]
                print(f"\n📌 Stages for '{task.lesson_name}':")
                for j, stage in enumerate(task.stages, 1):
                    status = "✓" if stage in task.completed_stages else "✗"
                    print(f"{j}. {stage} [{status}]")
                
                stage_num = int(input("\nSelect stage number to complete: ")) - 1
                if 0 <= stage_num < len(task.stages):
                    task.complete_stage(task.stages[stage_num])
                else:
                    print("❌ Invalid stage number!")
            else:
                print("❌ Invalid task number!")
                
        elif choice == "3":
            if not tasks:
                print("❌ No tasks to display!")
                continue
                
            print("\n" + "="*60)
            print("📊 ALL TASKS SUMMARY")
            print("="*60)
            for task in tasks:
                task.check_reminders()
                
        elif choice == "4":
            print("\n🎯 RUNNING SAMPLE DEMO...")
            demo_tasks = create_sample_tasks()
            for task in demo_tasks:
                task.check_reminders()
                
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please enter 1-5")


def main():
    """
    Main function to run the task management system
    """
    print("\n" + "="*60)
    print("🎬 AI VIDEO TUTORIAL TASK MANAGEMENT SYSTEM")
    print("="*60)
    print("\nThis system helps manage video tutorial tasks with:")
    print("✓ Task creation with due dates")
    print("✓ 5 workflow stages")
    print("✓ Automatic reminder escalation (Email → WhatsApp → IVR)")
    print("\nChoose mode:")
    print("1. Run Sample Demo (Quick preview)")
    print("2. Interactive Mode (Create your own tasks)")
    
    mode = input("\nEnter choice (1 or 2): ").strip()
    
    if mode == "1":
        print("\n🎯 RUNNING SAMPLE DEMO...\n")
        tasks = create_sample_tasks()
        for task in tasks:
            task.check_reminders()
    else:
        interactive_mode()


if __name__ == "__main__":
    main()