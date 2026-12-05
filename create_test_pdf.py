
from pypdf import PdfWriter

writer = PdfWriter()

writer.add_blank_page(width=595, height=842)

writer.encrypt(user_password="test123")

with open("protected_test.pdf", "wb") as file:
    writer.write(file)

print("Password-protected test PDF created!")
