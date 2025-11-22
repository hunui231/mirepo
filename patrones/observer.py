class NewsPublisher:
    def __init__(self):
        self._subscribers = []
    
    def subscribe(self, subscriber):
        self._subscribers.append(subscriber)
    
    def publish_news(self, news):
        for sub in self._subscribers:
            sub.update(news)

class EmailSubscriber:
    def update(self, news):
        print(f"Enviando email: {news}")

# Uso
publisher = NewsPublisher()
subscriber = EmailSubscriber()
publisher.subscribe(subscriber)
publisher.publish_news("Nueva noticia importante")