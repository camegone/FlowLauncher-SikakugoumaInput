#convert skk dictionary file to json file
import json

"""
marge lists to enable fuzzy search
[0nnn], [1nnn], [3nnn], [4nnn], [5nnn], [6nnn], [7nnn], [8nnn], [9nnn] => [-nnn] where n is integer and - is wildcard that matches any numbers
generate lists like:
[-nnn], [n-nn], [nn-n], [nnn-],
[--nn], [-n-n], [-nn-], [n--n], [n-n-], [nn--],
[---n], [--n-], [-n--], [n---]
"""

original_dict_path = './sikakugouma_dict.json'
json_file_path = './sikakugouma_fuzzy_dict.json'  # Output JSON file path

dict_inverse_path = './sikakugouma_inverse_dict.json'

def load_dict(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def append_set(d, key, value):
    # value should be a list
    if key in d:
        # concat set and list
        d[key] |= set(value)
    else:
        # SHOULD make a new set, not reference the original list
        d[key] = set(value)
    
    # print(key, d[key])

def convert_to_json(orig_dict):
    json_dict = {}
    # marge the lists to enable fuzzy search
    for i in range(0, 10):
        for j in range(0, 10):
            for k in range(0, 10):
                for l in range(0, 10):
                    for m in range(0, 10):
                        value = orig_dict.get(f"{i}{j}{k}{l}{m}", None)
                        if value is not None:
                            # 4 digits codes
                            append_set(json_dict, f"-{j}{k}{l}", value)
                            append_set(json_dict, f"{i}-{k}{l}", value)
                            append_set(json_dict, f"{i}{j}-{l}", value)
                            append_set(json_dict, f"{i}{j}{k}-", value)

                            append_set(json_dict, f"--{k}{l}", value)
                            append_set(json_dict, f"-{j}-{l}", value)
                            append_set(json_dict, f"-{j}{k}-", value)
                            append_set(json_dict, f"{i}--{l}", value)
                            append_set(json_dict, f"{i}-{k}-", value)
                            append_set(json_dict, f"{i}{j}--", value)

                            append_set(json_dict, f"---{l}", value)
                            append_set(json_dict, f"--{k}-", value)
                            append_set(json_dict, f"-{j}--", value)
                            append_set(json_dict, f"{i}---", value)


                            # 5 digits codes
                            append_set(json_dict, f"-{j}{k}{l}{m}", value)
                            append_set(json_dict, f"{i}-{k}{l}{m}", value)
                            append_set(json_dict, f"{i}{j}-{l}{m}", value)
                            append_set(json_dict, f"{i}{j}{k}-{m}", value)

                            append_set(json_dict, f"--{k}{l}{m}", value)
                            append_set(json_dict, f"-{j}-{l}{m}", value)
                            append_set(json_dict, f"-{j}{k}-{m}", value)
                            append_set(json_dict, f"{i}--{l}{m}", value)
                            append_set(json_dict, f"{i}-{k}-{m}", value)
                            append_set(json_dict, f"{i}{j}--{m}", value)

                            append_set(json_dict, f"---{l}{m}", value)
                            append_set(json_dict, f"--{k}-{m}", value)
                            append_set(json_dict, f"-{j}--{m}", value)
                            append_set(json_dict, f"{i}---{m}", value)
                            
                            append_set(json_dict, f"----{m}", value)
    
    # sort the list by 5 digit code
    dict_inverse = None
    with open(dict_inverse_path, 'r', encoding='utf-8') as f:
        dict_inverse = json.load(f)
    for key in json_dict:
        json_dict[key] = sorted(json_dict[key], key=lambda x: int(dict_inverse.get(x, '99999')))
    
    # return json.dumps(json_dict, ensure_ascii=False, indent=2)
    return json.dumps(json_dict, ensure_ascii=False)


def main():
    orig_dict = load_dict(original_dict_path)
    json_data = convert_to_json(orig_dict)

    with open(json_file_path, 'w', encoding='utf-8') as f:
        f.write(json_data)

    print(f"Converted {original_dict_path} to {json_file_path}")

if __name__ == "__main__":
    main()
