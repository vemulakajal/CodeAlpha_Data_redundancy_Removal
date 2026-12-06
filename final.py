import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

print("Supabase connected successfully!")


#Check Database connection
def check_connection():
    try:
        supabase.table("students").select("id").limit(1).execute()
        print("Cloud database connected successfully!")
        return True
    except Exception as error:
        print("Database connection error:",error)
        return False
#Register Student
def register_student():
    name=input("Enter student name:").strip()
    email=input("Enter student email:").strip().lower()

    if not name or not email:
        print("Invalid data!Name and email cannot be empty.")
        return

    if"@" not in email or "." not in email.split("@")[-1]:
        print("Invalid email format!")
        return

    try:
        result=(
            supabase.table("students")
            .select("id")
            .eq("email",email)
            .execute()
        )
        
        if result.data:
            print("Duplicate email detected!Registration rejected.")
            return

        supabase.table("students").insert({
            "name":name,
            "email":email
            }).execute()
            
        print("Unique student registered successfully!")
            
    except Exception as error:
            print("Registration failed:",error)

#View students
def view_students():
    try:
        result=(
            supabase.table("students")
            .select("*")
            .order("id")
            .execute()
        )
        if not result.data:
            print("No students found.")
            return

        print("\n--- Registered Students ---")

        for student in result.data:
            print(
                "ID:",student["id"],
                "|Name:",student["name"],
                "|Email:",student["email"]
            )

    except Exception as error:
        print("Unable to view students:",error)


#Search Student
def search_student():
    email=input("Enter email to search:").strip().lower()

    if not email:
        print("Email cannot be empty!")
        return
    try:
        result=(
            supabase.table("students")
            .select("*")
            .eq("email",email)
            .execute()
        )

        if result.data:
            print("Student found:",result.data[0])
        else:
            print("Student not found.")
    except Exception as error:
        print("Search failed:",error)


#Delete Student
def delete_student():
    email=input("Enter email to delete:").strip().lower()

    if not email:
        print("Email cannot be empty!")
        return

    try:
        result=(
            supabase.table("students")
            .delete()
            .eq("email",email)
            .execute()
        )

        if result.data:
            print("Student deleted successfully!")
        else:
            print("Student not found.")
    except Exception as error:
        print("Deletion failed:",error)


#MAIN PROGRAM
if check_connection():

    while True:
        print("\n===== DATA REDUNDANCY REMOVAL SYSTEM =====")
        print("1.Register Student")
        print("2.View Students")
        print("3.Search Student")
        print("4.Delete Student")
        print("5.Exit")

        choice=input("Enter your choice (1-5):").strip()

        if choice=="1":
            register_student()

        elif choice=="2":
            view_students()

        elif choice=="3":
            search_student()

        elif choice=="4":
            delete_student()

        elif choice=="5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice!Please select 1-5.")                    
