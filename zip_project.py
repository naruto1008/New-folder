
import zipfile
import os

def zip_project(output_filename="project_files.zip"):
    print(f"Zipping project to {output_filename}...")
    
    # Get the current directory
    root_dir = os.getcwd()
    
    with zipfile.ZipFile(output_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(root_dir):
            # Exclude directories
            dirs[:] = [d for d in dirs if d not in ['.venv', '.git', '__pycache__', 'models', 'uploads']]
            
            for file in files:
                if file == output_filename:
                    continue
                if file.endswith('.pyc'):
                    continue
                    
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, root_dir)
                
                print(f"Adding {arcname}")
                zipf.write(file_path, arcname)
                
    print("Zip creation complete.")

if __name__ == "__main__":
    zip_project()
