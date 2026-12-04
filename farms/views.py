from django.shortcuts import render
from django.db.models import Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated


from .models import Farm
from .permissions import IsOwnerRoleOrReadOnly
from .serializer import FarmSerializer

# Create your views here.

class FarmViewSet(viewsets.ModelViewSet):
    serializer_class=FarmSerializer
    permission_classes=[IsOwnerRoleOrReadOnly]

    def get_queryset(self):
        farms=Farm.objects.select_related('owner').order_by('-created_at')
        user=self.request.user
        visible = ~Q(verification_status=Farm.Status.REJECTED)
        if user.is_authenticated:
            visible=visible|Q(owner=user)
        return farms.filter(visible)


    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(detail=False,methods=['get'],permission_classes=[IsAuthenticated])
    def mine(self,request):
        farms=Farm.objects.filter(owner=request.user).order_by('-created_at')
        page=self.paginate_queryset(farms)
        serializer = self.get_serializer(page,many=True)
        return self.get_paginated_response(serializer.data)


    