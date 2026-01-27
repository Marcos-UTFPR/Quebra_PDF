import os
import PyPDF2 # Usada na manipulação do PDF, precisa do Poppler instalado com o caminho da pasta bin dele no PATH
import sys

# "python -m PyInstaller --onefile QuebraPDF.py"

# ----------------------------------------------------------------

def quebrarPDF(file):
    global diretorioPDFs
    print("Iniciando processo...")
    try:
        if ((file[len(file)-3:]) == "pdf"):
            print("Arquivos OK")
            try:
                pdf1File = open(file, 'rb')
            except Exception as err:
                print(f"Alerta - {err}\nPor favor, informe um arquivo com a extensão .PDF!")
            else:
                i = 1 # Contador dos PDFs
                while os.path.exists(diretorioPDFs+f'\\Pdf_Quebrado{i}'):
                    i+=1
                os.makedirs(diretorioPDFs+f'\\Pdf_Quebrado{i}')
                try:
                    pdf1Reader = PyPDF2.PdfReader(pdf1File)
                except AttributeError:
                    pdf1Reader = PyPDF2.PdfFileReader(pdf1File)
                j = 1 # Iniciando o contador das páginas
                pagesNumber = len(pdf1Reader.pages)
                for pageNum in range(pagesNumber):
                    try:
                        pdfWriter = PyPDF2.PdfWriter()
                    except AttributeError:
                        pdfWriter = PyPDF2.PdfFileWriter()

                    while os.path.exists(diretorioPDFs+f'\\Pdf_Quebrado{i}\\Pagina{j}.pdf'):
                        j += 1
                    pdfOutputFile = open(diretorioPDFs+f'\\Pdf_Quebrado{i}\\Pagina{j}.pdf', 'wb')
                    pageObj = pdf1Reader.pages[pageNum]
                    try:
                        pdfWriter.add_page(pageObj)
                    except AttributeError:
                        pdfWriter.addPage(pageObj)
                    print(f'Arquivo Pagina{j} na pasta Pdf_Quebrado{i}.pdf criado!')
                    pdfWriter.write(pdfOutputFile)
                    pdfOutputFile.close()
                    j += 1
                pdf1File.close()
        else:
            print("Por favor, informe um arquivo com a extensão .PDF!!")
    except Exception as e:
        print(f"Erro: {e}\nPor favor, informe um arquivo com a extensão .PDF!!!")

# ----------------------------------------------------------------

def getArgumentFile():
    if len(sys.argv) < 2:
        input("Arraste um arquivo sobre este script para abri-lo.\nPressione Enter para sair...")
        sys.exit()

    # Pega o primeiro argumento depois do script (o caminho do arquivo)
    filepath = sys.argv[1]

    if not os.path.isfile(filepath):
        input(f"O caminho não é um arquivo válido: {filepath}\nPressione Enter para sair...")
        sys.exit()

    # Aqui você faz o que quiser com o arquivo (por exemplo, ler o conteúdo)
    print(f"Adquirindo arquivo: {filepath}")
    return filepath

# ----------------------------------------------------------------

def main():
    file = getArgumentFile()
    diretorioAtual = str(os.getcwd())
    print("Diretório atual:"+diretorioAtual)
    global diretorioPDFs
    diretorioPDFs = diretorioAtual + '\\PDFs_Quebrados'
    if not os.path.exists(diretorioPDFs): # Cria a pasta para armazenar os PDFs se elas não existirem
        os.makedirs(diretorioPDFs)
    quebrarPDF(file)
    input("Pressione Enter para sair...")

# ----------------------------------------------------------------

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma encerrado via terminal...")