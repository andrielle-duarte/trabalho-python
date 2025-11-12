import PyPDF2
import tkinter
from tkinter import filedialog
import requests

url = "https://date.nager.at/api/v3/PublicHolidays/2025/BR"

payload = {}
headers = {
  'accept': 'application/json',
  'X-CSRF-TOKEN': 'pYBqfz7tfH5NFeqA2YXNhdZIsqRCMmef6FjOTNJz'
  }

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)

def Get_text_from_PDFfiles_usingPyPDF2(in_PdfFile):  
    reader = PyPDF2.PdfReader(in_PdfFile) 
    print(reader.pages[0].extract_text())

def Exemplo():
    root = tkinter.Tk()
    root.title("Titulo da janela")
    
    def select_file_and_process():
        file_path = filedialog.askopenfile(mode='rb', filetypes=[("PDF files", "*.pdf")])
        if file_path:
            Get_text_from_PDFfiles_usingPyPDF2(file_path)
    
    test = tkinter.Button(root, text="Liga LED")
    test['command'] = select_file_and_process
    test.pack()

    root.mainloop()

Exemplo()