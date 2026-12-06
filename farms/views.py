from django.shortcuts import render
from django.db.models import Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated

from django.utils import timezone
from .models import Farm,PickPost
from .permissions import IsOwnerRoleOrReadOnly,IsFarmOwnerOrReadOnly
from .serializer import FarmSerializer,PickPostSerializer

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



class PickPostViewSet(viewsets.ModelViewSet):
    serializer_class=PickPostSerializer
    permission_classes=[IsFarmOwnerOrReadOnly]

    def get_queryset(self):
        today = timezone.localdate()
        posts = PickPost.objects.select_related('farm').order_by('-updated_at')
        visible=Q(
            status=PickPost.Status.OPEN,
            available_from__lte=today,
            available_until__gte=today,
        ) & ~Q(farm__verification_status=Farm.Status.REJECTED)
        user = self.request.user
        if user.is_authenticated:
            visible = visible|Q(farm__owner=user)
        return posts.filter(visible)

    @action(detail=False,methods=['get'],permission_classes=[IsAuthenticated])
    def mine(self,request):
        posts=(PickPost.objects.filter(farm__owner=request.user)
               .select_related('farm').order_by('-updated_at'))
        page=self.paginate_queryset(posts)
        serializer=self.get_serializer(page,many=True)
        return self.get_paginated_response(serializer.data)


    