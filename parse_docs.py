import zipfile, xml.etree.ElementTree as ET, sys, json, os

file_mapping = {
    1: "Geçmişten Günümüze Ay.docx",
    2: "Ay ve İnanç.docx",
    3: "Günümüzde Ay.docx"
}

articles = {1: "Yazı bulunamadı", 2: "Yazı bulunamadı", 3: "Yazı bulunamadı"}

def read_docx(filename):
    try:
        z = zipfile.ZipFile(filename)
        xml_content = z.read('word/document.xml')
        tree = ET.fromstring(xml_content)
        text = []
        namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        for p in tree.findall('.//w:p', namespaces):
            texts = [node.text for node in p.findall('.//w:t', namespaces) if node.text]
            if texts:
                text.append(''.join(texts))
        return '\n\n'.join(text)
    except Exception as e:
        return None

search_paths = [
    '/home/balbal/Masaüstü/lunay-main/',
    '/home/balbal/Masaüstü/'
]

for id, docx_name in file_mapping.items():
    content = None
    for p in search_paths:
        if os.path.exists(os.path.join(p, docx_name)):
            content = read_docx(os.path.join(p, docx_name))
            break
        # fallback for txt
        txt_name = docx_name.replace(".docx", ".txt")
        if os.path.exists(os.path.join(p, txt_name)):
            with open(os.path.join(p, txt_name), "r", encoding="utf-8") as f:
                content = f.read()
            break
            
    if content:
        articles[id] = content

os.makedirs('/home/balbal/Masaüstü/lunay-main/src/data', exist_ok=True)
ts_content = f"export const ARTICLES: Record<number, string> = {json.dumps(articles, indent=2, ensure_ascii=False)};\n"
with open('/home/balbal/Masaüstü/lunay-main/src/data/articles.ts', 'w', encoding='utf-8') as f:
    f.write(ts_content)
