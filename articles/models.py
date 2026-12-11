from django.db import connection, models


def reset_article_sequence():
    with connection.cursor() as cursor:
        cursor.execute('SELECT COALESCE(MAX(id), 0) FROM articles_article')
        max_id = cursor.fetchone()[0]
        cursor.execute(
            "UPDATE sqlite_sequence SET seq = %s WHERE name = 'articles_article'",
            [max_id],
        )


class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Текст статьи')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создана')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Изменена')

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
        }
