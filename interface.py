import PyPDF2
import tkinter
from tkinter import filedialog
import requests
import re


def extrair_texto_pdf(arquivo_pdf):
    leitor = PyPDF2.PdfReader(arquivo_pdf)
    texto_completo = ""
    for pagina in leitor.pages:
        texto_completo += pagina.extract_text() + "\n"
    return texto_completo

def extrair_datas(texto):
    
    return re.findall(r"\d{4}-\d{2}-\d{2}", texto)


def obter_feriados(ano, pais="BR"):
    url = f"https://date.nager.at/api/v3/PublicHolidays/{ano}/{pais}"
    resposta = requests.get(url)
    if resposta.status_code == 200:
        dados = resposta.json()
        
        return set(item['date'] for item in dados)
    return set()


def verificar_feriados(lista_datas):
    anos = set(data.split("-")[0] for data in lista_datas)
    feriados = set()
    for ano in anos:
        feriados_api = obter_feriados(ano)
        feriados |= feriados_api
   
    return [data for data in lista_datas if data in feriados]


def selecionar_arquivo_e_processar():
    arquivo = filedialog.askopenfile(mode='rb', filetypes=[("Arquivos PDF", "*.pdf")])
    if arquivo:
        texto = extrair_texto_pdf(arquivo)
        datas_encontradas = extrair_datas(texto)
        feriados_encontrados = verificar_feriados(datas_encontradas)
        if feriados_encontrados:
            texto_resultado = "Feriados encontrados:\n" + "\n".join(feriados_encontrados)
        else:
            texto_resultado = "Nenhum feriado encontrado nas datas do PDF."
        label_resultados.config(text=texto_resultado)


root = tkinter.Tk()
root.title("Verificador de Feriados em PDF")

instrucoes = tkinter.Label(root, text="[translate:Escolha um arquivo PDF com datas para verificar quais são feriados no Brasil no ano de 2025.]")
instrucoes.pack(pady=10)

botao_selecionar = tkinter.Button(root, text="Selecionar arquivo PDF", command=selecionar_arquivo_e_processar)
botao_selecionar.pack(pady=5)

label_resultados = tkinter.Label(root, text="", justify="left")
label_resultados.pack(pady=10)

root.mainloop()
