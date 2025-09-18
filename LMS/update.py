# update.py
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(supabase_url, supabase_key)

def update_book_stock(book_id, new_stock):
    return sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute().data

def update_member_email(member_id, new_email):
    return sb.table("members").update({"email": new_email}).eq("member_id", member_id).execute().data

if __name__ == "__main__":
    print("Choose to update")
    print("1: Book stock 2:Member Email  3: Exit")
    
    while(True):
        n = int(input("Enter choice: "))
        if (n == 1):
            bid = int(input("Enter book id: "))
            stock = int(input("Enter new stock: "))
            print("Updated:", update_book_stock(bid, stock))

        elif (n == 2):
            mid = int(input("Enter member id: "))
            email = input("Enter new email: ").strip()
            print("Updated:", update_member_email(mid, email))
        elif(n==3):
            print("Exited")
            exit()

        else:
            print("Choose valid option")
