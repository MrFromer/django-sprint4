from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from blog.models import Category, Post


@pytest.mark.django_db
def test_author_can_view_post_after_category_deletion(client, user_client, user):
    category = Category.objects.create(slug='removed', title='Категория')
    post = Post.objects.create(
        title='Публикация без категории',
        text='Текст публикации',
        pub_date=timezone.now() - timedelta(minutes=1),
        author=user,
        category=category,
    )
    category.delete()

    detail = reverse('blog:post_detail', kwargs={'post_id': post.pk})
    profile = reverse('blog:profile', kwargs={'username': user.username})
    assert client.get(detail).status_code == 404
    for url in (detail, profile):
        response = user_client.get(url)
        assert response.status_code == 200
        assert 'Публикация без категории' in response.content.decode()
