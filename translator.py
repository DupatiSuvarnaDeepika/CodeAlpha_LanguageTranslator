from deep_translator import GoogleTranslator

text = input("Enter text: ")

translated = GoogleTranslator(
    source='auto',
    target='te'
).translate(text)

print("Translated Text:")
print(translated)