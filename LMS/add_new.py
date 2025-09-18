# add_new.py
#add new members and books
import os
from supabase import create_client, Client
from dotenv import load_dotenv
 
load_dotenv()
 
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(supabase_url, supabase_key)
 
def add_member(name, email):
    mem = {"name": name, "email": email}
    resp = sb.table("members").insert(mem).execute()
    return resp.data
 
def add_book(title, author, category, stock):
    mem = {"title": title, "author": author,"category":category,"stock":stock}
    resp = sb.table("books").insert(mem).execute()
    return resp.data

def add_record(members_id, books_id):
    mem = {"members_id": members_id, "books_id": books_id}
    resp = sb.table("borrow_records").insert(mem).execute()
    return resp.data

if __name__ == "__main__":
    print("choose 1: Add member 2: Add book 3:Add record 4: exit")
    while(True):
        n=int(input("Enter choice:"))
        if(n==1):
            name = input("Enter name: ").strip()
            email = input("Enter email: ").strip()
        
            added = add_member(name, email)
            print("Added:", added)
        elif(n==2):
            title = input("Enter title: ").strip()
            author= input("Enter author: ").strip()
            category= input("Enter category: ").strip()
            stock=int(input("Enter stock: ").strip())

            added = add_book(title, author, category, stock)
            print("Added:", added)
        elif(n==3):
            members_id=int(input("Enter member id:"))
            books_id=int(input("Enter books id:"))

            added = add_record(members_id, books_id)
            print("Added:", added)
        elif(n==4):
            print("Exited")
            exit()
        else:
            print("choose valid option")

