#!/usr/bin/env python3
"""
Quick Check - See Latest Data in MySQL
"""

import pymysql

def quick_check():
    try:
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password='Sanju@123',
            database='project_manager_db',
            charset='utf8mb4'
        )
        
        print("🔍 Quick Database Check")
        print("=" * 30)
        
        with connection.cursor() as cursor:
            # Check latest projects
            cursor.execute("SELECT name, status, priority, created_at FROM tasks_project ORDER BY created_at DESC LIMIT 3")
            projects = cursor.fetchall()
            
            print(f"\n📁 Latest Projects ({len(projects)}):")
            for project in projects:
                print(f"   - {project[0]} | {project[1]} | {project[2]} | {project[3]}")
            
            # Check latest tasks
            cursor.execute("SELECT title, status, project_id, created_at FROM tasks_task ORDER BY created_at DESC LIMIT 3")
            tasks = cursor.fetchall()
            
            print(f"\n✅ Latest Tasks ({len(tasks)}):")
            for task in tasks:
                print(f"   - {task[0]} | {task[1]} | Project ID: {task[2]} | {task[3]}")
            
            # Check total counts
            cursor.execute("SELECT COUNT(*) FROM tasks_project")
            project_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM tasks_task")
            task_count = cursor.fetchone()[0]
            
            print(f"\n📊 Total Counts:")
            print(f"   Projects: {project_count}")
            print(f"   Tasks: {task_count}")
        
        connection.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    quick_check()
