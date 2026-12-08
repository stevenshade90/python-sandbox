import json

file = r'C:\Users\steve\OneDrive\Desktop\my_doc.txt'

with open(file, 'a') as doc:
     doc.writelines("Hello,\n")
     doc.writelines("\nand goodbye")
     print("Written")

with open(file, 'r') as doc:
    all_lines = json.load(doc)
    word_count = len((str(all_lines)).split())
    print(f'Word count = {word_count}')

    for line in all_lines:
        print(line.strip())