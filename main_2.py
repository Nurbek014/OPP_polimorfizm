from translate import Translator

class Convertor:
    def ru_to_en(self, text):
        translator = Translator(from_lang='ru', to_lang='en')
        result = translator.translate(text)
        return result

    def en_to_ru(self, text):
        translator = Translator(from_lang='en', to_lang='ru')
        result = translator.translate(text)
        return result


convertor = Convertor()
print(convertor.en_to_ru("Hello World"))
print(convertor.ru_to_en("Привет Мир"))
