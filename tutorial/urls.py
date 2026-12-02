from django.urls import include, path
from rest_framework import routers
from django.contrib import admin
from tutorial.quickstart import views
from tutorial.quickstart.views import CustomAuthToken, RegistrarView, me, LogoutView, ResetTokenView, CardViewSet
from django.conf.urls.static import static
from django.conf import settings


router = routers.DefaultRouter()
router.register(r"users", views.UserViewSet)
router.register(r"groups", views.GroupViewSet)
router.register(r'cards', CardViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
    path('admin/', admin.site.urls),
    path("", include("tutorial.quickstart.urls")),
    path("api-token-auth/", CustomAuthToken.as_view(), name="api_token_auth"),
    path("register/", RegistrarView.as_view(), name='register'),
    path('me/', me, name='me'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('reset-token/', ResetTokenView.as_view(), name='reset_token'),
    ]


if settings.DEBUG:
    urlpatterns +=  static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)