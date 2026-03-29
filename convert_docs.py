import zipfile, xml.etree.ElementTree as ET, os

files = ["Geçmişten Günümüze Ay.docx", "Ay ve İnanç.docx", "Günümüzde Ay.docx"]
base_dir = "/home/balbal/Masaüstü/lunay-main/"

def docx_to_txt(filename):
    path = os.path.join(base_dir, filename)
    if not os.path.exists(path):
        print(f"Dosya bulunamadı: {path}")
        return
    
    try:
        z = zipfile.ZipFile(path)
        xml_content = z.read('word/document.xml')
        tree = ET.fromstring(xml_content)
        text = []
        namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        for p in tree.findall('.//w:p', namespaces):
            texts = [node.text for node in p.findall('.//w:t', namespaces) if node.text]
            if texts:
                text.append(''.join(texts))
        
        txt_path = path.replace(".docx", ".txt")
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write('\n\n'.join(text))
        print(f"Başarıyla dönüştürüldü: {txt_path}")
    except Exception as e:
        print(f"Hata - {filename}: {e}")

for f in files:
    docx_to_txt(f)
