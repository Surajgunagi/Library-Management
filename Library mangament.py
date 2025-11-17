#library management using dictionary
library={}
# Add new book
def add_book(book_id,  title,pages, year,author_name ):
    library[book_id]={
        'title':title,
        'pages':pages,
        'year':year,
        'author_name':author_name
    }


# remove book
def remove_book(book_id):
    if book_id in library:
        del library[book_id]
        print(f'Book with ID {book_id} removed from library.')
    else:
        print(f'Book with ID {book_id} not found in library.')
    
#search book
def search_book(book_id):
    if book_id in library:
        print(f'Book with ID  {book_id} found in library.')
    else:
        print(f'Book with ID {book_id} not found in library.')

#update book information
def update_book(book_id, new_info):
    if book_id in library:
        library[book_id].update(new_info)
        print(f'Book with ID {book_id} updated.')
    else:
        print(f'Book with ID {book_id} not found in library.')
        
#generate reports
def generate_report():
    if not library:
        print("No books in the library.")
    else:
        print("Library Report:")
        for book_id, info in library.items():
            print(f"Book ID: {book_id}, Info: {info}") 

# calculate statistics
def calculate_statistics():
    total_books=len(library)
    total_pages=sum(info['pages'] for info in library.values())
    genres={}
    for info in library.values():
        genre=info.get('genre','Unknown')
        genres[genre]=genres.get(genre,0)+1
        print("\n Library Statistics:")
    print(f"Total Books: {total_books}")
    print(f"Total Pages: {total_pages}")
    print("Books by Genre:")
    for genre, count in genres.items():
        print(f"{genre}: {count}")

# Sample usage
add_book("B001", "The Great Gatsby", 180, 1925, "F. Scott Fitzgerald")
add_book("B002", "To Kill a Mockingbird", 281, 1960, "Harper Lee")
add_book("B003", "1984", 328, 1949, "George Orwell")            

update_book("B002", {"pages": 285})
remove_book("B003")
generate_report()
calculate_statistics()

print("\n search results:")
results=search_book("B001")
if results:
    for book_id, info in results:
        print(f"Book ID: {book_id}, Info: {info}")

