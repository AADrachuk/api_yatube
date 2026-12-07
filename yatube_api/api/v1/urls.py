from django.urls import path  # type: ignore
from rest_framework.authtoken.views import obtain_auth_token  # type: ignore
from rest_framework.routers import DefaultRouter  # type: ignore

from api.views import CommentViewSet, GroupViewSet, PostViewSet

v1_router = DefaultRouter()
v1_router.register('posts', PostViewSet, basename='posts')
v1_router.register('groups', GroupViewSet, basename='groups')
v1_router.register(
    r'posts/(?P<post_id>\d+)/comments',
    CommentViewSet,
    basename='comments',
)

urlpatterns = [
    path('api-token-auth/', obtain_auth_token),
]
urlpatterns += v1_router.urls
