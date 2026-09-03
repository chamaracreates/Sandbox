num_of_books_s = 0
num_of_books_l = 0
tot_books = 0

while True:
    days = int(input("\nEnter number of late days(-1 to stop): "))
    if days == -1:
        break
    if days <= 7:
        print("Small fine")
        num_of_books_s = num_of_books_s + 1
    else: 
        print("Large fine")
        num_of_books_l = num_of_books_l + 1

    tot_books = tot_books + 1

print("\nNumber of books with small fines:",num_of_books_s)
print("Number of books with large fines:",num_of_books_l)
print("Total checked books:",tot_books)