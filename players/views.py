from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.contrib.auth.models import User

from .serializers import RegisterSerializer, PlayerProfileSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save()
        profile = user.player_profile

        return Response(
            PlayerProfileSerializer(profile).data,
            status=status.HTTP_201_CREATED
        )

class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = PlayerProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user.player_profile