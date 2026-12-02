import spacy

nlp = spacy.load("en_core_web_sm")

def ner(text):
    doc = nlp(text)

    result = []

    for ent in doc.ents:
        result.append({
            "text": ent.text,
            "label": ent.label_
        })

    return result