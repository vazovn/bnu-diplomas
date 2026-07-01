from docx import Document
import pandas as pd
import csv
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import RGBColor

## Conversion only works for Linux as docx2pdf requires Word
#from docx2pdf import convert
from doc2pdf import convert
import os
import sys

import re
import shutil

from pathlib import Path


# Set color
color = (139, 32, 32)  # Red color in RGB

## Convert word table to csv

def docx_table_to_csv(docx_filename, csv_filename):
    # Load the Word document
    doc = Document(docx_filename)
    
    # Assuming the table you want to convert is the first one in the document
    table = doc.tables[0]
    
    # Open a CSV file for writing
    with open(csv_filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        
        # Iterate through the rows in the table
        for row in table.rows:
            # Extract text from each cell in the row
            row_data = [cell.text for cell in row.cells]
            # Write the row to the CSV file
            writer.writerow(row_data)

## Formatting cells and paragraphs

def set_italic_and_color_run(run, color, fontsize):
    """
    Apply formatting to a run.
    """
    run.italic = True
    run.font.color.rgb = RGBColor(*color)
    run.font.size = Pt(fontsize)
    return run
    
def format_value_in_cell(paragraph,key,value):

     # Split the paragraph at the placeholder
     parts = paragraph.text.split(key)
     # Clear the paragraph
     paragraph.clear()
     italic_run = paragraph.add_run(str(value))
     fontsize = 9
     set_italic_and_color_run(italic_run,color,fontsize)


def format_value_in_paragraph(paragraph,key,value):
    # Split the paragraph at the placeholder
    parts = paragraph.text.split(key)
    # Clear the paragraph
    paragraph.clear()
    # Add the text before the placeholder
    if parts[0]:
        paragraph.add_run(parts[0])
    # Add the italicized new text
    italic_run = paragraph.add_run(str(value))
    fontsize = 14
    set_italic_and_color_run(italic_run,color,fontsize)
    # Add the text after the placeholder
    if parts[1]:
        paragraph.add_run(parts[1])


def convert_docx_to_pdf(input_path, output_path=None):
    try:
        # Check if the input file exists
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"The file {input_path} does not exist.")
        
        # Perform the conversion
        if output_path:
            convert(input_path, output_path)
        else:
            convert(input_path)
        
        print(f"Successfully converted {input_path} to PDF.")
    
    except Exception as e:
        print(f"An error occurred: {e}")


## Read each row in data file and replace in the respective paragraph (name, birthdate) 
## OR table (marks, prof names) in the template


def populate_template(row):

    global certificate_incremented_number
    global start_year_value


    doc = Document(template_path)  # Load the template for each new document
    doc_number = ''
    name = ''
    filename = ''
    for key, value in row.items():
        print('Key: '+key+' Value: ' + str(value))

        # In the text of the certificate
        for paragraph in doc.paragraphs:
            if key in paragraph.text:
                if key == "Document" or key == "Delivery":
                    paragraph.text = paragraph.text.replace(key, str(value))
                else :
                    format_value_in_paragraph(paragraph,key,value)

                # Needed to generate the filename
                if key == 'Document':
                    doc_number = str(value)
                elif key == 'Name':
                    name = str(value)

        filename = doc_number.strip()+'-'+name.strip()

        # In the tables in the certificate
        for table in doc.tables:
            for cell in table._cells:
                if key in cell.text:
                    for paragraph in cell.paragraphs:
                        if key == 'Bulgarian':
                            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                            format_value_in_cell(paragraph,key,value)
                        elif key == 'History':
                            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                            format_value_in_cell(paragraph,key,value)
                        elif key == 'Geography':
                            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                            format_value_in_cell(paragraph,key,value)
                        else:
                            format_value_in_cell(paragraph,key,value)
                        
                            
    return doc,filename


################## START OF THE SCRIPT FLOW ####################

certificate_incremented_number = input("ОБЩА НОМЕРАЦИЯ (от началото на БНУ) - въведи първия номер за годината: ")
print(type(certificate_incremented_number))
start_year_value = 1
delivery_date = input("Въведи датата на раздаване на дипломите: ")

schools = ["present", "distant", "stavanger"]

for eduform in schools:

    basedir = "./diplomas-bgschool-"+eduform
    print("BASEDIR : ", basedir)

    for i in range(1,13):
 
       word_table_file_path = Path(basedir+"/"+str(i)+"-grade/"+str(i)+"-grade-data-table-word.docx")
       grade_directory = Path(basedir+"/"+str(i)+"-grade/")
       csv_filename_path =  Path(basedir+"/"+str(i)+"-grade/"+str(i)+"-grade-data-table-word.docx.csv")
       pdf_dir_path = Path(str(grade_directory)+"/PDF-"+eduform.upper()+"-"+str(i)+"-grade")       

       if word_table_file_path.exists():

          print("Word table File exists :", word_table_file_path)

          # Input word and output csv files
          docx_filename = word_table_file_path  # Replace with the path to your .docx file
          csv_filename = csv_filename_path    # Replace with the desired path for the .csv file


          # Covnvert word table to csv
          docx_table_to_csv(docx_filename, csv_filename)


          # Load the cvs data
          data = pd.read_csv(csv_filename)  # Adjust the file path and format as needed
          #print(f"\n\n === Start CSV DATA: ", data, " END DATA === \n\n")
          # Load the template document with placeholders
          template_path = Path(basedir+"/"+str(i)+"-grade/"+str(i)+"-grade-template.docx")


          # Generate documents
          for idx, row in data.iterrows():
               print(f'Index :', idx)

               # Prepend the certificate numbers and the delivery date
               doc_number = str(certificate_incremented_number)+"-"+str(start_year_value)
               document = pd.Series({"Document": doc_number})
               delivery = pd.Series({"Delivery": delivery_date})
               row = pd.concat([delivery, row])
               row = pd.concat([document, row])

               # Increment the certificate numbers
               certificate_incremented_number = int(certificate_incremented_number)
               certificate_incremented_number +=1
               start_year_value +=1

               (filled_doc,filename) = populate_template(row)
               output_path = str(grade_directory)+"/"+filename+'.docx'  # Customize output path and filename
               filled_doc.save(output_path)
               print(f'Saved output_path: {output_path}')
               output_pdf = str(grade_directory)+"/"+filename+'.pdf'
               print(f'Saved output PDF: {output_pdf}')
               convert_docx_to_pdf(output_path,output_pdf)
               print(f'Saved PDF file: {output_pdf}')
               print(f'Certificate value :'+str(certificate_incremented_number)+"-"+str(start_year_value))

          # PUT PDF dirs here !!! By grade !
          if pdf_dir_path.is_dir():
              shutil.rmtree(pdf_dir_path)
              pdf_dir_path.mkdir(parents=True, exist_ok=True)
              print(f'PDF directory for {eduform}: {i}-grade deleted and re-created!')
          else:
              pdf_dir_path.mkdir(parents=True, exist_ok=True)
              print(f'PDF directory for {eduform}: {i}-grade created!')

          # Find and move all PDF files
          for pdf_file in grade_directory.glob("*.pdf"): 
              # Move the file
              shutil.move(str(pdf_file), str(pdf_dir_path))
              print(f"Moved: {pdf_file.name}")

          # Remove all docx and csv files
          for docx_file in grade_directory.glob("*.docx*"): 
              # Delete the files
              if docx_file.name.startswith(f"{i}-grade-template"):
                  print(f"Template not deleted: {docx_file.name}")
                  continue
              else:    
                  docx_file.unlink(missing_ok=True)
                  print(f"Deleted: {docx_file.name}")
                  
          

print('All documents generated.')
