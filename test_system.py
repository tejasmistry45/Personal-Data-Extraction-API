import requests
import json
from pdf_generator import generate_personal_data_pdf

def test_complete_workflow():
    """Test the complete system workflow"""
    base_url = "http://localhost:8000"
    
    print("🔄 Step 1: Generating sample PDF...")
    pdf_filename = "test_personal_data.pdf"
    generate_personal_data_pdf(pdf_filename)
    print("✅ PDF generated successfully!")
    
    print("\n🔄 Step 2: Uploading PDF to API...")
    with open(pdf_filename, 'rb') as f:
        files = {'file': (pdf_filename, f, 'application/pdf')}
        response = requests.post(f"{base_url}/upload", files=files)
    
    if response.status_code == 200:
        upload_result = response.json()
        file_id = upload_result['file_id']
        print(f"✅ Upload successful! File ID: {file_id}")
    else:
        print(f"❌ Upload failed: {response.text}")
        return
    
    print("\n🔄 Step 3: Fetching structured data...")
    response = requests.get(f"{base_url}/show-data/{file_id}")
    if response.status_code == 200:
        structured_data = response.json()
        print("✅ Structured data retrieved:")
        print(json.dumps(structured_data, indent=2))
    else:
        print(f"❌ Failed to get structured data: {response.text}")
    
    print("\n🔄 Step 4: Fetching masked data...")
    response = requests.get(f"{base_url}/show-masked/{file_id}")
    if response.status_code == 200:
        masked_data = response.json()
        print("✅ Masked data retrieved:")
        print(json.dumps(masked_data, indent=2))
    else:
        print(f"❌ Failed to get masked data: {response.text}")

if __name__ == "__main__":
    print("🚀 Testing Personal Data Extraction System")
    print("=" * 50)
    test_complete_workflow()
    