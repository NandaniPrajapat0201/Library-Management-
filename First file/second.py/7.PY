# Library Management System
books = [
    {"id": 101, "title": "Python Programming", "available": True},
    {'id': 102, "title": "Data Structures", "available": True},
    {'id': 103, "title": "Machine Learning", "available": False},
]
def display_books():
    print("\nID\tTitle\t\t\tStatus")
    print("_" * 40)
    for book in books:
        status = "Available" if book["available"] else "Issued"
        print(f'{book["id"]} \t{book["title"]}\t\t{status}')

def issued_books():
    book_id = int(input("Enter Book ID to issue: "))
    for boook in books:
        if book["id"] == book_id:
            if not book["available"]: book ["available"] = True
            print("Book issued successfully")
            print("Book already issued.")
            return()
        print("book not foundfg")
    
            