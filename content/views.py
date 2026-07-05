from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny

from .models import (
    MasterData,
    ClassDefinition,
    FactionDefinition,
    TraitDefinition,
    SkillDefinition,
    CardDefinition,
)
from .serializer import MasterDataSerializer, ClassDefinitionSerializer, FactionDefinitionSerializer, \
    TraitDefinitionSerializer, SkillDefinitionSerializer, CardDefinitionSerializer


class MasterVersionAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        master = MasterData.objects.order_by("-updated_at").first()

        if master is None:
            return Response({
                "version": 0,
                "updated_at": None,
            })

        return Response(MasterDataSerializer(master).data)


class ClassListAPIView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = ClassDefinition.objects.all()
    serializer_class = ClassDefinitionSerializer


class FactionListAPIView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = FactionDefinition.objects.all()
    serializer_class = FactionDefinitionSerializer


class TraitListAPIView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = TraitDefinition.objects.all()
    serializer_class = TraitDefinitionSerializer


class SkillListAPIView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = SkillDefinition.objects.all()
    serializer_class = SkillDefinitionSerializer


class CardListAPIView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = CardDefinition.objects.all()
    serializer_class = CardDefinitionSerializer