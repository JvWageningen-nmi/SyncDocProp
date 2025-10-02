import os
import sys
import yaml
import logging
from docx import Document
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QLabel, QPushButton, QListWidget, QWidget

CONFIG_FILENAME = "project_properties.yaml"

# Setup logging
logging.basicConfig(filename="error_log.txt", level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s")

def read_yaml_config(folder_path):
    """Reads YAML configuration file from the specified folder."""
    config_path = os.path.join(folder_path, CONFIG_FILENAME)
    
    if not os.path.exists(config_path):
        print(f"Configuration file '{CONFIG_FILENAME}' not found in {folder_path}.")
        return None

    with open(config_path, 'r', encoding='utf-8') as file:
        return yaml.safe_load(file)

def update_custom_properties(docx_path, properties):
    """Updates or adds custom properties in a Word document only if they already exist."""
    try:
        print(f"\nNow processing: {os.path.basename(docx_path)}")
        document = Document(docx_path)

        # Get existing custom properties
        existing_properties = document.custom_properties

        for key, value in properties.items():
            # Check if the property exists in the document
            if existing_properties[key]:
                if value is None:
                    document.custom_properties[key] = None  # Remove property
                else:
                    document.custom_properties[key] = str(value)  # Store as string
                print(f"- Updated property '{key}'")
            else:
                print(f"- Property '{key}' not found, skipping update.")

        document.save(docx_path)
        return docx_path, None  # Successful processing

    except Exception as e:
        logging.error(f"Error processing {docx_path}: {e}")
        return docx_path, str(e)  # Return error message


def process_folder(folder_path):
    """Processes all Word files in the given folder."""
    properties = read_yaml_config(folder_path)
    if not properties:
        print("No valid properties found in the configuration file.")
        return [], []

    processed_files = []
    error_files = []

    for file in os.listdir(folder_path):
        if file.endswith(".docx") and not file.startswith("~$"):
            doc_path = os.path.join(folder_path, file)
            result, error = update_custom_properties(doc_path, properties)
            if error:
                error_files.append(f"{result} (Error: {error})")
            else:
                processed_files.append(result)

    return processed_files, error_files

class FileProcessingWindow(QMainWindow):
    def __init__(self, processed_files, error_files):
        super().__init__()

        self.setWindowTitle("File Processing Results")
        self.setGeometry(100, 100, 800, 600)

        layout = QVBoxLayout()

        self.processed_label = QLabel("Processed Files:")
        layout.addWidget(self.processed_label)

        self.processed_list = QListWidget()
        self.processed_list.addItems(processed_files)
        layout.addWidget(self.processed_list)

        self.error_label = QLabel("Files with Errors:")
        layout.addWidget(self.error_label)

        self.error_list = QListWidget()
        self.error_list.addItems(error_files)
        layout.addWidget(self.error_list)

        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.close)
        layout.addWidget(self.close_button)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

def run_gui(processed_files, error_files):
    app = QApplication(sys.argv)
    window = FileProcessingWindow(processed_files, error_files)
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python add_custom_properties.py <folder_path>")
    else:
        folder = sys.argv[1]
        processed_files, error_files = process_folder(folder)
        run_gui(processed_files, error_files)
