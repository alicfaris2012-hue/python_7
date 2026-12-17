class Book:
    def __init__(self, title, author, total_pages):
        self.title = title
        self.author = author
        self.total_pages = total_pages
        self.pages_read = 0

    def show_info(self):
        print(f"'{self.title}' by {self.author} — {self.pages_read} of {self.total_pages} pages read")

    def read(self, pages):
        if pages > 0:
            self.pages_read = min(self.total_pages, self.pages_read + pages)

    def remaining_pages(self):
        left = self.total_pages - self.pages_read
        print(f"{left} pages to go")
        return left
