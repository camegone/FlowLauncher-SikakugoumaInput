#convert skk dictionary file to json file
import json

"""
```
0000 /亠/
00000 /亠/
0010 /主/
0010 /亶/
0010 /壅/
0010 /立/
0010 /童/
0010 /鏖/
0010 /韲/
```
=> {"亠": "0000", "亠": "00000", "主": "0010", "亶": "0010", "壅": "0010", "立": "0010", "童": "0010", "鏖": "0010", "韲": "0010"}
"""

skk_file_path = 'SKK_JISYO.shikakugoma'  # Replace with your SKK dictionary file path
json_file_path = 'sikakugouma_inverse_dict.json'  # Output JSON file path

def load_skk_dict(file_path):
    skk_dict = {}
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith(';'):  # Skip empty lines and comments
                parts = line.split(' /')
                if len(parts) == 2:
                    code = parts[0].strip()
                    kanjis = parts[1].strip().split('/')
                    for kanji in kanjis:
                        if kanji in skk_dict:
                            skk_dict[kanji].append(code)
                        else:
                            skk_dict[kanji] = [code]
    # print(skk_dict)
    return skk_dict

def convert_to_json(skk_dict):
    # inverse the dictionary
    json_dict = {}
    for key, value in skk_dict.items():
        # prefer 5 digit code than 4 digits
        for v in value:
            if len(v) == 5:
                json_dict[key] = v

    # return json.dumps(json_dict, ensure_ascii=False, indent=2)
    return json.dumps(json_dict, ensure_ascii=False)
def main():
    skk_dict = load_skk_dict(skk_file_path)
    json_data = convert_to_json(skk_dict)

    with open(json_file_path, 'w', encoding='utf-8') as f:
        f.write(json_data)

    print(f"Converted {skk_file_path} to {json_file_path}")

if __name__ == "__main__":
    main()
