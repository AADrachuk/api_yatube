from django.contrib.auth import get_user_model  # type: ignore
from django.db import models  # type: ignore

from posts.constants import TITLE_CHAR_LIMIT

User = get_user_model()


class Group(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    slug = models.SlugField('URL-метка', unique=True)
    description = models.TextField('Описание')

    class Meta:
        default_related_name = 'groups'

    def __str__(self):
        return self.title[:TITLE_CHAR_LIMIT]


class Post(models.Model):
    text = models.TextField('Текст поста')
    pub_date = models.DateTimeField(
        'Дата публикации',
        auto_now_add=True
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор',
    )
    image = models.ImageField(
        'Картинка',
        upload_to='posts/',
        null=True,
        blank=True
    )
    group = models.ForeignKey(
        Group,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name='Группа',
    )

    class Meta:
        default_related_name = 'posts'

    def __str__(self):
        return self.text[:TITLE_CHAR_LIMIT]


class Comment(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор',
    )
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        verbose_name='Пост',
    )
    text = models.TextField('Текст комментария')
    created = models.DateTimeField(
        'Дата добавления',
        auto_now_add=True,
        db_index=True,
    )

    class Meta:
        default_related_name = 'comments'

    def __str__(self):
        return (
            f'Комментарий {self.author} '
            f'к посту: {self.post.text[:TITLE_CHAR_LIMIT]}'
        )
