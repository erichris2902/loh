from django.urls import path

from .views import (
    MasterVersionAPIView,
    ClassListAPIView,
    FactionListAPIView,
    TraitListAPIView,
    SkillListAPIView,
    CardListAPIView,
)

urlpatterns = [
    path("version/", MasterVersionAPIView.as_view(), name="master-version"),
    path("classes/", ClassListAPIView.as_view(), name="master-classes"),
    path("factions/", FactionListAPIView.as_view(), name="master-factions"),
    path("traits/", TraitListAPIView.as_view(), name="master-traits"),
    path("skills/", SkillListAPIView.as_view(), name="master-skills"),
    path("cards/", CardListAPIView.as_view(), name="master-cards"),
]