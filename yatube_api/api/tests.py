from django.urls import path  # type: ignore
from rest_framework.authtoken.views import obtain_auth_token  # type: ignore
from rest_framework.routers import DefaultRouter  # type: ignore

from api.views import CommentViewSet, GroupViewSet, PostViewSet

router = DefaultRouter()
router.register('posts', PostViewSet, basename='posts')
router.register('groups', GroupViewSet, basename='groups')
router.register(
    r'posts/(?P<post_id>\d+)/comments',
    CommentViewSet,
    basename='comments',
)

urlpatterns = [
    path('v1/api-token-auth/', obtain_auth_token),
]
urlpatterns += router.urls
