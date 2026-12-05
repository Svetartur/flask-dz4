from dataclasses import dataclass

@dataclass
class Article:
    id: int
    title: str
    text: str

class ArticleModel:
    def __init__(self):
        self.articles = [
            Article(1, "Одесса у моря", "Одесса — город с особенной атмосферой, историей и видом на Чёрное море."),
            Article(2, "История архитектуры", "Старые здания помогают увидеть, как менялся город на протяжении лет."),
            Article(3, "Городские прогулки", "Иногда лучше всего знакомиться с городом во время обычной прогулки.")
        ]
        self.next_id = 4

    def get_all(self):
        return self.articles.copy()

    def add(self, title, text):
        title = title.strip()
        text = text.strip()
        if not title or not text:
            return False
        self.articles.append(Article(self.next_id, title, text))
        self.next_id += 1
        return True

    def delete(self, article_id):
        old_length = len(self.articles)
        self.articles = [article for article in self.articles if article.id != article_id]
        return len(self.articles) != old_length
