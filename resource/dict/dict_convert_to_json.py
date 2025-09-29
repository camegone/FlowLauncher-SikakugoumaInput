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
=> {"0000": "亠", "00000": "亠", "0010": ["主", "亶", "壅", "立", "童", "鏖", "韲"]}
"""

skk_file_path = 'SKK_JISYO.shikakugoma'  # Replace with your SKK dictionary file path
json_file_path = 'sikakugouma_dict.json'  # Output JSON file path

dict_inverse_path = './sikakugouma_inverse_dict.json'

def load_skk_dict(file_path):
    skk_dict = {}
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(';'):
                continue
            parts = line.split(' /')
            if len(parts) < 2:
                continue
            key = parts[0].strip()
            values = [part.strip().rstrip('/') for part in parts[1:]]
            if key in skk_dict:
                if isinstance(skk_dict[key], list):
                    skk_dict[key].extend(values)
                else:
                    skk_dict[key] = [skk_dict[key]] + values
            else:
                skk_dict[key] = values if len(values) > 1 else values[0]
    return skk_dict

def convert_to_json(skk_dict):
    json_dict = {}
    for key, value in skk_dict.items():
        if isinstance(value, list):
            json_dict[key] = value
        else:
            json_dict[key] = [value]
    
    # sort the list by 5 digit code
    dict_inverse = None
    with open(dict_inverse_path, 'r', encoding='utf-8') as f:
        dict_inverse = json.load(f)
    for key in json_dict:
        json_dict[key].sort(key=lambda x: int(dict_inverse.get(x, '99999')))
    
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
