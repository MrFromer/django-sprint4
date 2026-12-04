"""Reusable publication queries."""
from django.db.models import Count, Q
from django.utils import timezone


def publication_visibility():
    return Q(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )


def published_posts(queryset):
    return queryset.filter(publication_visibility())


def with_related_objects(queryset):
    return queryset.select_related('author', 'category', 'location')


def post_cards(queryset):
    return with_related_objects(queryset).annotate(
        comment_count=Count('comments'),
    ).order_by('-pub_date', '-pk')
