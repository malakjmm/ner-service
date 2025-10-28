import spacy

nlp = spacy.load("en_core_web_sm")

class NERService:
    @staticmethod
    def extract_entities(text: str):
        doc = nlp(text)
        entities = []

        for ent in doc.ents:
            entities.append({
                "text": ent.text,
                "label": ent.label_,
                "start_char": ent.start_char,
                "end_char": ent.end_char
            })

        return entities
