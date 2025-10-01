import json
import pyperclip
from flox import Flox

dict_code2kanji_path = "./resource/dict/sikakugouma_dict.json"
dict_kanji2code_path = "./resource/dict/sikakugouma_inverse_dict.json"
dict_fuzzy_path = "./resource/dict/sikakugouma_fuzzy_dict.json"

icon_path = "./resource/icon.png"

class SikakugoumaInput(Flox):
    _dict_code2kanji = None
    _dict_kanji2code = None
    _dict_fuzzy = None
    
    def get_dict_kanji2code(self):
        if self._dict_kanji2code is None:
            with open(dict_kanji2code_path, "r", encoding="utf-8") as f:
                self._dict_kanji2code = json.load(f)
        return self._dict_kanji2code

    def get_dict_code2kanji(self):
        if self._dict_code2kanji is None:
            with open(dict_code2kanji_path, "r", encoding="utf-8") as f:
                self._dict_code2kanji = json.load(f)
        return self._dict_code2kanji
    
    def get_dict_fuzzy(self):
        if self._dict_fuzzy is None:
            with open(dict_fuzzy_path, "r", encoding="utf-8") as f:
                self._dict_fuzzy = json.load(f)
        return self._dict_fuzzy
    
    def is_fuzzy_code(self, code):
        if len(code) != 4 and len(code) != 5:
            return False
        for char in code:
            if char not in "0123456789-":
                return False
        return True

    def query(self, query):
        # DO SOMETHING
        if 4 <= len(query) <= 5:
            kanji_list = None
            if query.isdigit():
                if query in self.get_dict_code2kanji():
                    kanji_list = self.get_dict_code2kanji().get(query, None)
            elif self.is_fuzzy_code(query):
                if self.settings.get("allow_fuzzy_search"):
                    if query in self.get_dict_fuzzy():
                        kanji_list = self.get_dict_fuzzy().get(query, None)
            
            if kanji_list is not None:
                for kanji in kanji_list:
                        self.add_item(
                            title = f"{kanji}: {self.get_dict_kanji2code().get(kanji, 'N/A')}",
                            subtitle = f"Copy {kanji} to clipboard",
                            method = self.copy_to_clipboard,
                            parameters = [kanji],
                            icon = icon_path
                        )
            else:
                self.add_item(
                    title = f"No kanji found for code {query}",
                    subtitle = "Try another code",
                    icon = icon_path
                )
                    
        elif len(query) == 1 and not query.isdigit():
            kanji = query
            if kanji in self.get_dict_kanji2code():
                code = self.get_dict_kanji2code()[kanji]
                self.add_item(
                    title = f"{kanji} => {code}",
                    subtitle = f"Copy {code} to clipboard",
                    method = self.copy_to_clipboard,
                    parameters = [code],
                    icon = icon_path
                )
        else:
            self.add_item(
                title = "Input (4 or 5 digit code => Kanji) or (Kanji => 5 digit code)",
                subtitle = "Sikakugouma Kanji Input Method",
                icon = icon_path
                )
        
    
    def copy_to_clipboard(self, text):
        pyperclip.copy(text)

if __name__ == "__main__":
    SikakugoumaInput().run()