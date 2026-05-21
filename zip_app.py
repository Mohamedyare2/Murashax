import os
import zipfile

def create_deploy_zip(source_dir, output_zip):
    print(f"Creating zip file: {output_zip} from {source_dir}")
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            if '__pycache__' in root or '.venv' in root or '.git' in root or 'virtualenv' in root:
                continue
            for file in files:
                if file.endswith('.zip') or file == 'zip_app.py':
                    continue
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, source_dir)
                zipf.write(file_path, rel_path)
    print("Zipped successfully!")

if __name__ == '__main__':
    source = r'c:\Users\Administrator\Downloads\Exam\Xildhibaan\campaign_system'
    dest = r'c:\Users\Administrator\Downloads\Exam\Xildhibaan\campaign_system.zip'
    create_deploy_zip(source, dest)
