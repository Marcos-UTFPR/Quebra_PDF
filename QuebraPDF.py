"""Module providing a method that breaks down a PDF file into its pages."""

import os
import sys
import PyPDF2 # Usada na manipulação do PDF

# Nota 9.86/10 no Pylint
# OBS: precisa do Poppler instalado com o caminho da pasta bin dele no PATH
# "python -m PyInstaller --onefile QuebraPDF.py"

DESTINATION_FOLDER = "PDFs_Quebrados"

NEW_PDF_FOLDER = "Pdf_Quebrado"

NEW_PDF_NAME = "Pagina"

# ----------------------------------------------------------------

def break_pdf(file):
    """Breaks down a PDF file into its pages, creating a new file for each page."""
    print("Iniciando processo...")
    if (file[len(file)-3:]) == "pdf":
        print("Arquivo OK")

        with open(file, 'rb') as pdf_file:
            i = 1 # Contador dos PDFs
            while os.path.exists(DESTINATION_FOLDER + f'\\{NEW_PDF_FOLDER}{i}'):
                i+=1
            new_pdf_path = DESTINATION_FOLDER + f'\\{NEW_PDF_FOLDER}{i}'
            os.makedirs(new_pdf_path)

            try:
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                cryptography_flag = pdf_reader.is_encrypted
            except AttributeError:
                pdf_reader = PyPDF2.PdfFileReader(pdf_file)
                cryptography_flag = pdf_reader.isEncrypted

            if cryptography_flag:
                password = input("PDF está criptografado!\nPor favor, informe a senha: ")
                success_flag = pdf_reader.decrypt(password)
                while success_flag == 0:
                    # Retorna 1 ou 2 se deu certo, 0 caso contrário
                    password = input("Erro! Senha errada!\nPor favor, informe a senha: ")
                    success_flag = pdf_reader.decrypt(password)

            j = 1 # Iniciando o contador das páginas
            pages_number = len(pdf_reader.pages)

            for page_number in range(pages_number):
                try:
                    pdf_writer = PyPDF2.PdfWriter()
                except AttributeError:
                    pdf_writer = PyPDF2.PdfFileWriter()

                while os.path.exists(new_pdf_path + f'\\{NEW_PDF_NAME}{j}.pdf'):
                    j += 1

                with open(new_pdf_path + f'\\{NEW_PDF_NAME}{j}.pdf', 'wb') as output_pdf_file:
                    page_obj = pdf_reader.pages[page_number]
                    try:
                        pdf_writer.add_page(page_obj)
                    except AttributeError:
                        pdf_writer.addPage(page_obj)
                    print(f'Arquivo {NEW_PDF_NAME}{j} na pasta {NEW_PDF_FOLDER}{i}.pdf criado!')
                    pdf_writer.write(output_pdf_file)
                    output_pdf_file.close()
                j += 1

            pdf_file.close()
    else:
        print("Por favor, informe um arquivo com a extensão .PDF!!")

# ----------------------------------------------------------------

def get_argument_file():
    """Returns the file path of the first command-line argument."""
    if len(sys.argv) < 2:
        input("Arraste um arquivo sobre este script para abri-lo.\nPressione Enter para sair...")
        sys.exit(0)

    # Pega o primeiro argumento depois do script (o caminho do arquivo)
    filepath = sys.argv[1]

    if not os.path.isfile(filepath):
        input(f"O caminho não é um arquivo válido: {filepath}\nPressione Enter para sair...")
        sys.exit(0)

    # Aqui você faz o que quiser com o arquivo (por exemplo, ler o conteúdo)
    print(f"Adquirindo arquivo: {filepath}")
    return filepath

# ----------------------------------------------------------------

def main():
    """Main method."""
    file = get_argument_file()
    current_directory = str(os.getcwd())
    print(f"Diretório atual: {current_directory}")

    # Cria a pasta para armazenar os PDFs se ela não existir
    if not os.path.exists(DESTINATION_FOLDER):
        os.makedirs(DESTINATION_FOLDER)

    break_pdf(file)
    input("Pressione Enter para sair...")

# ----------------------------------------------------------------

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma encerrado via terminal...")
