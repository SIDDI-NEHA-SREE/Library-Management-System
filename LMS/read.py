#read.py
# list books,search books,show members and borrowed details
from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv()
 
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(supabase_url, supabase_key)
 
def list_members():
    return sb.table("members").select("*").order("member_id").execute().data

def list_books():
    return sb.table("books").select("*").order("book_id").execute().data

def list_records():
    return sb.table("borrow_records").select("record_id, borrow_date, return_date, members(name), books(title)").execute().data

def search_member(member_id):
    resp = sb.table("members").select("*").eq("member_id", member_id).execute()
    return resp.data

def search_book(book_id):
    resp = sb.table("books").select("*").eq("book_id", book_id).execute()
    return resp.data

if __name__ == "__main__":
    print("choose 1: Members 2: Books 3:Records 4:Search 5: Exit")
    while(True):
        n=int(input("Enter choice:"))
        if(n==1):
            members = list_members()
            if members:
                print("Members:")
                for p in members:
                    print(f"{p['member_id']}: {p['name']} - email:{p['email']}")
            else:
                print("No members found.")
        elif(n==2):
            books = list_books()
            if books:
                print("Books:")
                for p in books:
                    print(f"{p['book_id']}: {p['title']} - Author:{p['author']} - Category:{p['category']} - Stock:{p['stock']}")
            else:
                print("No books found.")
        elif n == 3:
            records = list_records()
            if records:
                print("Borrow Records:")
                for r in records:
                    print(f"Record {r['record_id']} - Member:{r['members']['name']} - Book:{r['books']['title']} - Borrowed:{r['borrow_date']} - Returned:{r['return_date']}")
            else:
                print("No records found.")
        elif n == 4:
            print("Choose to search")
            print("1:Members 2:Books 3:Exit")
            m = int(input("Choose: "))
            if m == 1:
                member_id = int(input("Enter member id to search: "))
                result = search_member(member_id)
                if result:
                    p = result[0]
                    print(f"Found: {p['member_id']} - {p['name']} - email:{p['email']}")
                else:
                    print("No member found.")
            elif m == 2:
                book_id = int(input("Enter book id to search: "))
                result = search_book(book_id)
                if result:
                    p = result[0]
                    print(f"Found: {p['book_id']} - {p['title']} - Author:{p['author']} - Category:{p['category']} - Stock:{p['stock']}")
                else:
                    print("No book found.")
            else:
                continue
        elif(n==5):
            print("Exited")
            exit()
        else:
            print("choose valid option")