from pathlib import Path

# Read FAQ file
def read_faq(path):
    sections = []

    for line in Path(path).read_text(encoding='utf-8').splitlines():

        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections


# Load FAQ sections
faq_path = Path(__file__).parent / "Data" / "faq.md"
sections = read_faq(faq_path)


# Search for an answer
def find_answer(question):

    words = question.lower().replace("?", "").replace(".", "").split()

    stop_words = ["what", "is", "are", "the", "a", "an", "how", "do", "i", "can", "to", "for"]

    words = [word for word in words if word not in stop_words]

    best_section = None
    best_score = 0

    for section in sections:

        title_words = section["title"].lower().split()

        score = 0

        for word in words:
            if word in title_words:
                score += 1

        if score > best_score:
            best_score = score
            best_section = section

    if best_section:
        return {
            "answer": best_section["text"],
            "source": best_section["title"],
            "mode": "faq"
        }

    return None