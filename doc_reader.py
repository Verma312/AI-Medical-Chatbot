from docx import Document #import library to save document
import os # provide os function to intract with the os


def get_disease_info(disease_name): #declare function to get disease information from document
    file_name = "Disease.docx" # specify file name to read the document

    if not os.path.exists(file_name): # check if the file exists in the current directory
        print(f"Error: '{file_name}' file not found.") # print error message
        return {}

    try: # try to read document and extract disease info
        document = Document(file_name) # document object read to object

        disease_data = {} 
        current_section = None 
        found = False

        search_keyword = disease_name.lower().strip() # search keyword to find disease

        headings = [
            "Description:",
            "Symptoms:",
            "Causes:",
            "Home Care:",
            "Treatment:",
            "Prevention:",
            "When to Consult a Doctor:",
            "Emergency Symptoms:",
            "Disclaimer:"
        ]

        for para in document.paragraphs: # each paragraph in document to extract
            text = para.text.strip() # paragraph to strip text remove extra space 

            if not text:
                continue

            # Check Disease Name
            if text.lower().startswith("disease:"):
                disease = text.split(":", 1)[1].strip()

                if disease.lower() == search_keyword: # if disease name is found in document set found to true and store disease name in dictionary
                    found = True
                    disease_data["Disease"] = disease
                    current_section = None
                    continue

                elif found: # disease is found stop reading further
                    break

            if found:

                if text in headings:
                    current_section = text[:-1]
                    disease_data[current_section] = ""
                    continue

                if current_section:
                    disease_data[current_section] += text + "\n"

        return disease_data # disease data return to function

    except Exception as e: # exception handling if any error occur
        print("Error reading file:", str(e))
        return {}
    
