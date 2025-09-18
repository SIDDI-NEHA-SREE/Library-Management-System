# delete.py
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(supabase_url, supabase_key)

def delete_member(member_id):
    borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).execute().data
    if borrowed:
        return f"Cannot delete member {member_id}, books still borrowed."
    return sb.table("members").delete().eq("member_id", member_id).execute().data

def delete_book(book_id):
    borrowed = sb.table("borrow_records").select("*").eq("book_id", book_id).execute().data
    if borrowed:
        return f"Cannot delete book {book_id}, still borrowed."
    return sb.table("books").delete().eq("book_id", book_id).execute().data

if __name__ == "__main__":
    print("1: Delete Member  2: Delete Book  3: Exit")
    n = int(input("Enter choice: "))
    while(True):
        if (n == 1):
            mid = int(input("Enter member id: "))
            print(delete_member(mid))

        elif( n == 2):
            bid = int(input("Enter book id: "))
            print(delete_book(bid))
        elif(n==3):
            print("Exited")
            exit()

        else:
            print("Choose valid option")
